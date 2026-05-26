import axios, { AxiosInstance } from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface DeploymentPlan {
  release_id: string;
  system_name: string;
  current_status: 'GREEN' | 'AMBER' | 'RED';
  deployment_context: string;
  strategy: string;
  milestones: Array<{
    milestone_id: string;
    name: string;
    description: string;
    target_completion: string;
    status: string;
    completion_percentage: number;
    runbook_steps: Array<{
      step_id: string;
      sequence: number;
      title: string;
      description: string;
      estimated_duration_minutes: number;
      script_or_command?: string;
      technical_notes?: string;
      business_impact?: string;
    }>;
  }>;
  readiness_checklists: Array<{
    item_id: string;
    title: string;
    description: string;
    status: 'PASSED' | 'PENDING' | 'IN_PROGRESS' | 'FAILED';
    assigned_to?: string;
  }>;
  okrs: Array<{
    objective: string;
    key_results: Record<string, any>;
    aligned_milestones: string[];
  }>;
  lens_data: {
    business: {
      summary: string;
      critical_milestone: string;
      impact_narrative?: string;
      risk_narrative?: string;
    };
    technical: {
      summary: string;
      critical_milestone: string;
      execution_log_excerpt?: string;
      diagnostics?: Record<string, any>;
    };
  };
  created_at: string;
  updated_at: string;
  owner_email?: string;
  estimated_go_live: string;
  change_failure_rate: number;
  max_acceptable_downtime_minutes: number;
}

export const deploymentApi = {
  generateDeployment: async (payload: {
    deployment_context: string;
    strategy: string;
    system_name: string;
    estimated_go_live: string;
    owner_email?: string;
  }): Promise<DeploymentPlan> => {
    const response = await apiClient.post('/api/framework/generate', payload);
    return response.data;
  },

  getDeployment: async (releaseId: string): Promise<DeploymentPlan> => {
    const response = await apiClient.get(`/api/deployments/${releaseId}`);
    return response.data;
  },

  listDeployments: async (): Promise<DeploymentPlan[]> => {
    const response = await apiClient.get('/api/deployments');
    return response.data;
  },

  translateStatus: async (payload: {
    execution_log: string;
    target_audience: 'business-descriptive' | 'technical-diagnostic';
    release_id?: string;
    context?: Record<string, any>;
  }) => {
    const response = await apiClient.post('/api/status/translate', payload);
    return response.data;
  },
};
