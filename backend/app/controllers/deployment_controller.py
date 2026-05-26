"""
FastAPI controllers for deployment endpoints.
Implements /api/framework/generate and /api/status/translate.
"""

import logging
from fastapi import APIRouter, HTTPException
from ..schemas.deployment import (
    DeploymentGenerationRequest,
    StatusTranslationRequest,
    StatusTranslationResponse,
    DeploymentPlan,
)
from ..services.deployment_service import DeploymentService
from ..services.llm_service import LLMService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["deployment"])


class DeploymentController:
    """Controller for deployment endpoints."""
    
    def __init__(self, deployment_service: DeploymentService, llm_service: LLMService):
        self.deployment_service = deployment_service
        self.llm_service = llm_service
    
    def register_routes(self, app):
        """Register all routes with FastAPI app."""
        
        @app.post("/api/framework/generate", response_model=DeploymentPlan)
        async def generate_framework(request: DeploymentGenerationRequest):
            """
            Generate a comprehensive deployment framework.
            
            Takes deployment context and strategy to produce granular execution plan.
            """
            try:
                deployment_plan = self.deployment_service.generate_deployment_plan(
                    deployment_context=request.deployment_context,
                    strategy=request.strategy,
                    system_name=request.system_name,
                    estimated_go_live=request.estimated_go_live,
                    owner_email=request.owner_email,
                )
                return deployment_plan
            except Exception as e:
                logger.error(f"Error generating framework: {str(e)}")
                raise HTTPException(status_code=500, detail=str(e))
        
        @app.post("/api/status/translate", response_model=StatusTranslationResponse)
        async def translate_status(request: StatusTranslationRequest):
            """
            Translate raw execution logs into audience-appropriate narratives.
            
            Supports 'business-descriptive' and 'technical-diagnostic' audiences.
            """
            try:
                translation = self.llm_service.translate_status(
                    execution_log=request.execution_log,
                    target_audience=request.target_audience,
                    context=request.context,
                )
                
                return StatusTranslationResponse(
                    original_log=request.execution_log,
                    translated_summary=translation.get("translated_summary", ""),
                    audience=request.target_audience,
                    key_takeaways=translation.get("key_takeaways", []),
                    recommended_actions=translation.get("recommended_actions", []),
                )
            except Exception as e:
                logger.error(f"Error translating status: {str(e)}")
                raise HTTPException(status_code=500, detail=str(e))
        
        @app.get("/api/deployments/{release_id}", response_model=DeploymentPlan)
        async def get_deployment(release_id: str):
            """Retrieve a specific deployment plan."""
            try:
                deployment = self.deployment_service.get_deployment_plan(release_id)
                if not deployment:
                    raise HTTPException(status_code=404, detail="Deployment not found")
                return deployment
            except Exception as e:
                logger.error(f"Error retrieving deployment: {str(e)}")
                raise HTTPException(status_code=500, detail=str(e))
        
        @app.get("/api/deployments", response_model=list[DeploymentPlan])
        async def list_deployments():
            """List all deployment plans."""
            try:
                return self.deployment_service.get_all_deployments()
            except Exception as e:
                logger.error(f"Error listing deployments: {str(e)}")
                raise HTTPException(status_code=500, detail=str(e))
