"""
Strictly typed Pydantic schemas for DeploymentPlan and related entities.
Ensures uniform data contract across frontend, backend, and plugin adapters.
"""

from typing import List, Optional, Dict, Any
from enum import Enum
from pydantic import BaseModel, Field


class StatusEnum(str, Enum):
    """Unified status enum for all components."""
    PASSED = "PASSED"
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"


class GateStatusEnum(str, Enum):
    """Status for readiness gates."""
    PASSED = "PASSED"
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"


class ReleaseStatusEnum(str, Enum):
    """Overall release status."""
    GREEN = "GREEN"
    AMBER = "AMBER"
    RED = "RED"


class RunbookStep(BaseModel):
    """A single execution step within a runbook."""
    step_id: str = Field(..., description="Unique identifier for the step")
    sequence: int = Field(..., description="Execution order")
    title: str = Field(..., description="Human-readable step title")
    description: str = Field(..., description="Detailed step description")
    estimated_duration_minutes: int = Field(default=5, description="Expected runtime")
    script_or_command: Optional[str] = Field(None, description="Technical command/script")
    dependencies: List[str] = Field(default_factory=list, description="IDs of prerequisite steps")
    status: StatusEnum = Field(default=StatusEnum.PENDING)
    technical_notes: Optional[str] = Field(None, description="Deep-dive technical details")
    business_impact: Optional[str] = Field(None, description="Business-facing impact description")


class Milestone(BaseModel):
    """A major checkpoint in the deployment."""
    milestone_id: str = Field(..., description="Unique identifier")
    name: str = Field(..., description="Milestone name")
    description: str = Field(...)
    target_completion: str = Field(..., description="ISO format timestamp")
    runbook_steps: List[RunbookStep] = Field(default_factory=list)
    status: StatusEnum = Field(default=StatusEnum.PENDING)
    completion_percentage: float = Field(default=0.0, ge=0, le=100)


class ReadinessChecklistItem(BaseModel):
    """A pre-deployment or gate checklist item."""
    item_id: str = Field(...)
    title: str = Field(...)
    description: str = Field(...)
    status: GateStatusEnum = Field(default=GateStatusEnum.PENDING)
    assigned_to: Optional[str] = Field(None)
    notes: Optional[str] = Field(None)


class OKRSet(BaseModel):
    """Key Results tied to the deployment's success metrics."""
    objective: str = Field(..., description="High-level objective")
    key_results: Dict[str, Any] = Field(
        default_factory=dict,
        description="Measurable KRs with targets and current values"
    )
    aligned_milestones: List[str] = Field(default_factory=list, description="Milestone IDs supporting this OKR")


class BusinessLensData(BaseModel):
    """Business-facing narrative lens."""
    summary: str = Field(..., description="Executive summary (no technical jargon)")
    critical_milestone: str = Field(..., description="Next critical business milestone")
    impact_narrative: Optional[str] = Field(None, description="Business impact story")
    risk_narrative: Optional[str] = Field(None, description="Any risks to business continuity")


class TechnicalLensData(BaseModel):
    """Technical diagnostic lens."""
    summary: str = Field(..., description="Technical status summary")
    critical_milestone: str = Field(..., description="Next critical technical step")
    execution_log_excerpt: Optional[str] = Field(None, description="Recent log lines")
    diagnostics: Optional[Dict[str, Any]] = Field(None, description="System metrics, errors, etc.")


class LensData(BaseModel):
    """Dual-perspective data for Audience Lens toggle."""
    business: BusinessLensData
    technical: TechnicalLensData


class DeploymentPlan(BaseModel):
    """
    Comprehensive, strictly typed Deployment Plan schema.
    Serves as the unified contract for all UI, API, and plugin interactions.
    """
    release_id: str = Field(..., description="Unique release identifier")
    system_name: str = Field(..., description="System/product being deployed")
    current_status: ReleaseStatusEnum = Field(default=ReleaseStatusEnum.AMBER)
    deployment_context: str = Field(..., description="Context/brief for the deployment")
    strategy: str = Field(default="industry-standard", description="Deployment strategy type")
    
    # Core components
    milestones: List[Milestone] = Field(default_factory=list)
    readiness_checklists: List[ReadinessChecklistItem] = Field(default_factory=list)
    okrs: List[OKRSet] = Field(default_factory=list)
    
    # Audience-aware data
    lens_data: LensData = Field(...)
    
    # Additional metadata
    created_at: str = Field(..., description="ISO format creation timestamp")
    updated_at: str = Field(..., description="ISO format last update timestamp")
    owner_email: Optional[str] = Field(None)
    estimated_go_live: str = Field(..., description="ISO format estimated go-live time")
    change_failure_rate: float = Field(default=0.0, ge=0, le=1, description="Current CFR %")
    max_acceptable_downtime_minutes: int = Field(default=0)


class DeploymentGenerationRequest(BaseModel):
    """Request body for /api/framework/generate endpoint."""
    deployment_context: str = Field(..., description="Context (e.g., 'Core Banking Migration')")
    strategy: str = Field(
        default="industry-standard",
        description="Strategy flag: 'industry-standard' or 'ai-optimized'"
    )
    system_name: str = Field(default="Unknown System")
    estimated_go_live: str = Field(..., description="ISO format go-live timestamp")
    owner_email: Optional[str] = Field(None)


class StatusTranslationRequest(BaseModel):
    """Request body for /api/status/translate endpoint."""
    execution_log: str = Field(..., description="Raw technical execution log/status")
    target_audience: str = Field(
        default="business-descriptive",
        description="'business-descriptive' or 'technical-diagnostic'"
    )
    release_id: Optional[str] = Field(None)
    context: Optional[Dict[str, Any]] = Field(None, description="Additional context")


class StatusTranslationResponse(BaseModel):
    """Response for /api/status/translate endpoint."""
    original_log: str
    translated_summary: str
    audience: str
    key_takeaways: List[str]
    recommended_actions: List[str]
