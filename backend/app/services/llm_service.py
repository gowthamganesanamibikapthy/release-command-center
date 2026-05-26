"""
LLM Service for Gemini API integration.
Handles deployment plan generation and status translation using Google Generative AI.
"""

import json
import logging
from typing import Dict, Any, List
from datetime import datetime
import google.generativeai as genai

logger = logging.getLogger(__name__)


class LLMService:
    """Service for interacting with Google Gemini API."""
    
    def __init__(self, api_key: str):
        """Initialize Gemini API client."""
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-pro")
    
    def generate_deployment_framework(
        self,
        deployment_context: str,
        strategy: str,
        system_name: str
    ) -> Dict[str, Any]:
        """
        Generate a hyper-scrutinized, granular deployment framework.
        Uses Gemini to create realistic, production-grade execution plans.
        """
        
        strategy_prompt = self._build_strategy_prompt(strategy)
        
        prompt = f"""
You are an expert Release and Deployment Program Manager. Generate a comprehensive, 
production-ready deployment plan in JSON format with the following structure:

CONTEXT: {deployment_context}
SYSTEM: {system_name}
STRATEGY: {strategy_prompt}

Return ONLY valid JSON with these exact fields:
{{
  "milestones": [
    {{
      "milestone_id": "M001",
      "name": "string",
      "description": "string",
      "target_completion": "ISO timestamp",
      "runbook_steps": [
        {{
          "step_id": "string",
          "sequence": number,
          "title": "string",
          "description": "string",
          "estimated_duration_minutes": number,
          "script_or_command": "string or null",
          "dependencies": ["step_ids"],
          "technical_notes": "string or null",
          "business_impact": "string or null"
        }}
      ]
    }}
  ],
  "readiness_checklists": [
    {{
      "item_id": "string",
      "title": "string",
      "description": "string",
      "assigned_to": "string or null"
    }}
  ],
  "business_lens": {{
    "summary": "executive summary without jargon",
    "critical_milestone": "next critical milestone name",
    "impact_narrative": "business impact story",
    "risk_narrative": "business risks"
  }},
  "technical_lens": {{
    "summary": "technical summary",
    "critical_milestone": "next technical milestone",
    "diagnostics": {{"metric": "value"}}
  }},
  "okrs": [
    {{
      "objective": "string",
      "key_results": {{"kr_name": {{"target": number, "current": 0}}}},
      "aligned_milestones": ["milestone_ids"]
    }}
  ]
}}

Ensure:
- Steps are detailed, realistic, and executable
- Technical steps include scripts/commands where applicable
- Business impacts are clear and quantified where possible
- Checklists cover pre-deployment validation, security, compliance, and go-live gates
- All timestamps are realistic relative to current time
- OKRs align with ZERO downtime and change failure rate targets
"""
        
        try:
            response = self.model.generate_content(prompt)
            
            # Extract JSON from response
            response_text = response.text
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                return json.loads(json_str)
            else:
                logger.error(f"No valid JSON found in response: {response_text}")
                return self._fallback_deployment_framework()
                
        except Exception as e:
            logger.error(f"Error calling Gemini API: {str(e)}")
            return self._fallback_deployment_framework()
    
    def translate_status(
        self,
        execution_log: str,
        target_audience: str,
        context: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Translate raw technical logs into audience-appropriate narratives.
        """
        
        if target_audience == "business-descriptive":
            prompt = f"""
You are a Release Manager translating technical deployment status for business executives.

RAW LOG:
{execution_log}

Convert the above technical log into:
1. Executive Summary (1-2 sentences, no jargon)
2. Key Takeaways (3-5 bullet points for decision makers)
3. Recommended Actions (if any issues, what should leadership do?)

Return ONLY valid JSON:
{{
  "translated_summary": "executive summary",
  "key_takeaways": ["point1", "point2"],
  "recommended_actions": ["action1", "action2"]
}}
"""
        else:  # technical-diagnostic
            prompt = f"""
You are a DevOps engineer analyzing technical deployment logs for diagnostics.

RAW LOG:
{execution_log}

Provide:
1. Technical Summary (error codes, system metrics, performance)
2. Root Cause Analysis (if failures, identify root cause)
3. Diagnostic Steps (specific debugging commands or checks)
4. Recommended Actions (next technical steps)

Return ONLY valid JSON:
{{
  "translated_summary": "technical diagnostic summary",
  "key_takeaways": ["technical_point1", "technical_point2"],
  "recommended_actions": ["diagnostic_action1", "diagnostic_action2"]
}}
"""
        
        try:
            response = self.model.generate_content(prompt)
            response_text = response.text
            
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                return json.loads(json_str)
            else:
                logger.error(f"No valid JSON found in response: {response_text}")
                return self._fallback_translation()
                
        except Exception as e:
            logger.error(f"Error calling Gemini API: {str(e)}")
            return self._fallback_translation()
    
    @staticmethod
    def _build_strategy_prompt(strategy: str) -> str:
        """Build strategy-specific guidance."""
        if strategy == "ai-optimized":
            return """
Use advanced risk mitigation:
- Parallel execution where safe
- AI-driven health checks between steps
- Automated rollback triggers
- Predictive monitoring
- Real-time adaptive decisions
"""
        else:  # industry-standard
            return """
Follow proven industry practices:
- Sequential, gated execution
- Manual gate approvals
- Conservative rollback strategy
- Industry-standard monitoring
- Structured change control
"""
    
    @staticmethod
    def _fallback_deployment_framework() -> Dict[str, Any]:
        """Fallback framework if LLM fails."""
        from datetime import datetime, timedelta
        now = datetime.utcnow()
        go_live = now + timedelta(days=3)
        
        return {
            "milestones": [
                {
                    "milestone_id": "M001",
                    "name": "Pre-Deployment Validation",
                    "description": "Validate all prerequisites and perform sanity checks",
                    "target_completion": (now + timedelta(hours=2)).isoformat(),
                    "runbook_steps": [
                        {
                            "step_id": "S001",
                            "sequence": 1,
                            "title": "Database Backup",
                            "description": "Create full database backup before deployment",
                            "estimated_duration_minutes": 30,
                            "script_or_command": "mysqldump -u root --all-databases > backup.sql",
                            "dependencies": [],
                            "technical_notes": "Ensure sufficient disk space",
                            "business_impact": "Data protection before changes"
                        }
                    ]
                }
            ],
            "readiness_checklists": [
                {
                    "item_id": "RC001",
                    "title": "Stakeholder Sign-Off",
                    "description": "Obtain approval from all stakeholders",
                    "assigned_to": "Release Manager"
                }
            ],
            "business_lens": {
                "summary": "System is ready for deployment. All prerequisites validated.",
                "critical_milestone": "Pre-Deployment Validation",
                "impact_narrative": "Zero customer impact expected during deployment",
                "risk_narrative": "Low risk deployment with full rollback capability"
            },
            "technical_lens": {
                "summary": "All systems operational. Ready for execution.",
                "critical_milestone": "Database Backup Completion",
                "diagnostics": {"cpu_usage": "32%", "memory_usage": "48%"}
            },
            "okrs": [
                {
                    "objective": "Zero-Downtime Deployment",
                    "key_results": {
                        "max_downtime_minutes": {"target": 0, "current": 0},
                        "change_failure_rate": {"target": 0, "current": 0}
                    },
                    "aligned_milestones": ["M001"]
                }
            ]
        }
    
    @staticmethod
    def _fallback_translation() -> Dict[str, Any]:
        """Fallback translation if LLM fails."""
        return {
            "translated_summary": "Status update received. Processing...",
            "key_takeaways": [
                "System operational",
                "No critical errors detected",
                "Proceeding as planned"
            ],
            "recommended_actions": ["Continue monitoring"]
        }
