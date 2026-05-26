"""
Business logic service for deployment operations.
Orchestrates schema validation, data persistence, and workflow.
"""

import logging
from datetime import datetime
from typing import Dict, Any, Optional
from ..schemas.deployment import (
    DeploymentPlan,
    Milestone,
    RunbookStep,
    ReadinessChecklistItem,
    OKRSet,
    ReleaseStatusEnum,
    LensData,
    BusinessLensData,
    TechnicalLensData,
)
from .llm_service import LLMService

logger = logging.getLogger(__name__)


class DeploymentService:
    """Service for deployment plan management and orchestration."""
    
    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service
        self.deployments: Dict[str, DeploymentPlan] = {}
    
    def generate_deployment_plan(
        self,
        deployment_context: str,
        strategy: str,
        system_name: str,
        estimated_go_live: str,
        owner_email: Optional[str] = None,
    ) -> DeploymentPlan:
        """
        Generate a complete deployment plan using LLM.
        """
        
        # Get framework from LLM
        framework = self.llm_service.generate_deployment_framework(
            deployment_context=deployment_context,
            strategy=strategy,
            system_name=system_name,
        )
        
        now = datetime.utcnow()
        release_id = f"REL-{now.strftime('%Y%m%d%H%M%S')}"
        
        # Parse milestones
        milestones = [
            Milestone(
                milestone_id=m.get("milestone_id", f"M{idx}"),
                name=m.get("name", "Milestone"),
                description=m.get("description", ""),
                target_completion=m.get("target_completion", now.isoformat()),
                runbook_steps=[
                    RunbookStep(
                        step_id=s.get("step_id", f"S{sidx}"),
                        sequence=s.get("sequence", sidx),
                        title=s.get("title", ""),
                        description=s.get("description", ""),
                        estimated_duration_minutes=s.get("estimated_duration_minutes", 5),
                        script_or_command=s.get("script_or_command"),
                        dependencies=s.get("dependencies", []),
                        technical_notes=s.get("technical_notes"),
                        business_impact=s.get("business_impact"),
                    )
                    for sidx, s in enumerate(m.get("runbook_steps", []), 1)
                ]
            )
            for idx, m in enumerate(framework.get("milestones", []), 1)
        ]
        
        # Parse checklists
        checklists = [
            ReadinessChecklistItem(
                item_id=c.get("item_id", f"RC{idx}"),
                title=c.get("title", ""),
                description=c.get("description", ""),
                assigned_to=c.get("assigned_to"),
            )
            for idx, c in enumerate(framework.get("readiness_checklists", []), 1)
        ]
        
        # Parse OKRs
        okrs = [
            OKRSet(
                objective=o.get("objective", ""),
                key_results=o.get("key_results", {}),
                aligned_milestones=o.get("aligned_milestones", []),
            )
            for o in framework.get("okrs", [])
        ]
        
        # Build lens data
        business_lens = BusinessLensData(
            summary=framework.get("business_lens", {}).get("summary", ""),
            critical_milestone=framework.get("business_lens", {}).get("critical_milestone", ""),
            impact_narrative=framework.get("business_lens", {}).get("impact_narrative"),
            risk_narrative=framework.get("business_lens", {}).get("risk_narrative"),
        )
        
        technical_lens = TechnicalLensData(
            summary=framework.get("technical_lens", {}).get("summary", ""),
            critical_milestone=framework.get("technical_lens", {}).get("critical_milestone", ""),
            diagnostics=framework.get("technical_lens", {}).get("diagnostics"),
        )
        
        lens_data = LensData(business=business_lens, technical=technical_lens)
        
        # Create DeploymentPlan
        deployment_plan = DeploymentPlan(
            release_id=release_id,
            system_name=system_name,
            current_status=ReleaseStatusEnum.AMBER,
            deployment_context=deployment_context,
            strategy=strategy,
            milestones=milestones,
            readiness_checklists=checklists,
            okrs=okrs,
            lens_data=lens_data,
            created_at=now.isoformat(),
            updated_at=now.isoformat(),
            owner_email=owner_email,
            estimated_go_live=estimated_go_live,
        )
        
        # Store in memory (in production, persist to database)
        self.deployments[release_id] = deployment_plan
        logger.info(f"Created deployment plan: {release_id}")
        
        return deployment_plan
    
    def get_deployment_plan(self, release_id: str) -> Optional[DeploymentPlan]:
        """Retrieve a deployment plan by ID."""
        return self.deployments.get(release_id)
    
    def get_all_deployments(self) -> list[DeploymentPlan]:
        """Get all deployment plans."""
        return list(self.deployments.values())
    
    def update_milestone_status(
        self,
        release_id: str,
        milestone_id: str,
        status: str,
        completion_percentage: float = 0.0,
    ) -> Optional[DeploymentPlan]:
        """Update milestone status and recalculate overall status."""
        deployment = self.deployments.get(release_id)
        if not deployment:
            return None
        
        for milestone in deployment.milestones:
            if milestone.milestone_id == milestone_id:
                milestone.status = status
                milestone.completion_percentage = completion_percentage
                break
        
        deployment.updated_at = datetime.utcnow().isoformat()
        self._recalculate_overall_status(deployment)
        
        return deployment
    
    def _recalculate_overall_status(self, deployment: DeploymentPlan) -> None:
        """Recalculate overall deployment status based on milestones."""
        if not deployment.milestones:
            deployment.current_status = ReleaseStatusEnum.GREEN
            return
        
        total_completion = sum(m.completion_percentage for m in deployment.milestones) / len(
            deployment.milestones
        )
        
        # Simple logic: adjust as needed
        if any(m.status == "FAILED" for m in deployment.milestones):
            deployment.current_status = ReleaseStatusEnum.RED
        elif total_completion >= 100:
            deployment.current_status = ReleaseStatusEnum.GREEN
        else:
            deployment.current_status = ReleaseStatusEnum.AMBER
