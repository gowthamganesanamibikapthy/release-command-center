"""
Main FastAPI application entry point.
Release & Deployment Command Center backend.
"""

import logging
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from app.services.llm_service import LLMService
from app.services.deployment_service import DeploymentService
from app.controllers.deployment_controller import DeploymentController

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Release & Deployment Command Center",
    description="AI-powered deployment orchestration platform",
    version="1.0.0",
)

# Configure CORS
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:8000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
gemini_api_key = os.getenv("GEMINI_API_KEY", "")
if not gemini_api_key:
    logger.warning("GEMINI_API_KEY not set. LLM features will use fallback mode.")

llm_service = LLMService(api_key=gemini_api_key) if gemini_api_key else None
deployment_service = DeploymentService(llm_service=llm_service)
deployment_controller = DeploymentController(
    deployment_service=deployment_service,
    llm_service=llm_service,
)

# Register routes
deployment_controller.register_routes(app)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Release Command Center Backend"}


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Release & Deployment Command Center API",
        "version": "1.0.0",
        "docs": "/docs",
    }


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("SERVER_HOST", "0.0.0.0")
    port = int(os.getenv("SERVER_PORT", "8000"))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    
    uvicorn.run(
        app,
        host=host,
        port=port,
        log_level="info",
    )
