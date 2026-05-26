# Release Command Center - System Architecture

## Design Philosophy

The Release & Deployment Command Center follows a **modular, plug-and-play** architecture designed for enterprise deployment orchestration. Every component adheres to the principle of **unified data contracts**, enabling seamless integration of external data sources without tight coupling.

## Core Architecture

### 1. Unified Data Contract Layer

**Purpose**: Ensure all data flowing through the system conforms to standardized schemas.

**Implementation**: Pydantic models in `backend/app/schemas/deployment.py`

**Key Models**:
- `DeploymentPlan` - Root entity containing entire deployment
- `Milestone` - Major checkpoint with runbook steps
- `RunbookStep` - Atomic execution unit
- `ReadinessChecklistItem` - Pre-deployment gate
- `OKRSet` - Deployment success metrics
- `LensData` - Dual-perspective narrative container

**Benefit**: Frontend always receives consistent JSON structure, regardless of data source.

```python
# Example: All deployment data flows through this contract
deployment = DeploymentPlan(
    release_id="REL-2026-001",
    milestones=[...],
    readiness_checklists=[...],
    okrs=[...],
    lens_data=LensData(
        business=BusinessLensData(...),
        technical=TechnicalLensData(...)
    )
)
```

### 2. Controller-Adapter-Service Pattern

```
┌─────────────────┐
│   API Request   │
└────────┬────────┘
         │
         ▼
┌──────────────────────────┐
│  DeploymentController    │ ◄─── Handles HTTP
│  (Route Registration)    │      Request/Response
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  DeploymentService       │ ◄─── Business Logic
│  (Plan Generation)       │      Orchestration
└────────┬─────────────────┘
         │
    ┌────┴────┬──────────┐
    ▼         ▼          ▼
  ┌─────┐  ┌────────┐  ┌───────────┐
  │DAO │  │Adapter │  │LLMService │ ◄─── Data Access
  └─────┘  └────────┘  │(Gemini)   │      & External
           (Jira,     └───────────┘      Integration
           SN, etc.)
```

**Controllers** (`app/controllers/`)
- Receive HTTP requests
- Validate input schemas
- Delegate to services
- Return standardized responses

**Services** (`app/services/`)
- Implement business logic
- Orchestrate workflows
- Manage data transformations
- Coordinate with external systems

**Adapters** (`app/adapters/`)
- Map external data formats to unified schema
- Handle service-specific authentication
- Translate domain models

### 3. Dual-Lens Architecture (Frontend)

Every piece of deployment data is presented in two audience-optimized perspectives:

```
┌─────────────────────────────────────┐
│      Unified Deployment Plan        │
│      (DeploymentPlan Schema)        │
└──────────┬──────────────────────────┘
           │
    ┌──────┴──────┐
    ▼             ▼
┌────────────┐  ┌─────────────┐
│  Business  │  │  Technical  │
│  Lens      │  │  Lens       │
├────────────┤  ├─────────────┤
│• Summary   │  │• Detailed   │
│• Impact    │  │  Status     │
│• Risk      │  │• Error      │
│• Milestone │  │  Logs       │
│• Status    │  │• Metrics    │
└────────────┘  └─────────────┘
    │                │
    └────┬───────────┘
         ▼
┌──────────────────┐
│ Frontend Toggle  │
│ (Audience Lens)  │
└──────────────────┘
```

**Business Lens**:
- Executive summaries
- Business impact narratives
- High-level milestone names
- Risk summaries
- Green/Amber/Red status indicators

**Technical Lens**:
- Detailed diagnostic logs
- Error stack traces
- System metrics
- Step-by-step runbook execution
- Performance data

**Frontend Logic**:
```typescript
// Same data, different presentation
if (audience === 'business') {
  displayBusinessNarrative(deployment.lens_data.business);
} else {
  displayTechnicalDetails(deployment.lens_data.technical);
}
```

### 4. Plugin/Adapter Layer

Enables external data sources to integrate without core changes.

```
[External Data Source]
        │
        ▼
┌────────────────────┐
│  Custom Adapter    │ ◄─── Implements AdapterInterface
│  (implements map)  │
│  to unified schema │
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│  DeploymentPlan    │ ◄─── Unified Contract
│  JSON Output       │
└────────┬───────────┘
         │
         ▼
    [Frontend Dashboard]
```

**Adapter Template Structure**:
```python
class CustomAdapter(AdapterInterface):
    
    async def authenticate(self, credentials):
        # Step 1: Connect to external service
        pass
    
    async def fetch_deployment_data(self, release_id):
        # Step 2: Retrieve raw data
        raw_data = {}
        return raw_data
    
    def map_to_deployment_plan(self, raw_data):
        # Step 3: Transform to unified schema
        deployment = {
            "milestones": [...],
            "readiness_checklists": [...],
            "okrs": [...],
            "business_lens": {...},
            "technical_lens": {...}
        }
        return deployment
```

**Pre-built Templates**:
1. **JiraAdapter**: Jira Epic → Milestones, Stories → Steps
2. **ServiceNowAdapter**: Change Request → Deployment Plan
3. **GitHubActionsAdapter**: Workflow Runs → Milestones

### 5. LLM Service Integration

Gemini API integration for intelligent plan generation and status translation.

**Capabilities**:
1. **Framework Generation** (`/api/framework/generate`)
   - Input: Deployment context + strategy flag
   - Output: Granular milestones, steps, checklists, OKRs
   - Fallback: Returns intelligent defaults if API fails

2. **Status Translation** (`/api/status/translate`)
   - Input: Raw execution logs + target audience
   - Output: Tailored narrative (business or technical)
   - Fallback: Basic status categorization

**Architecture**:
```python
class LLMService:
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
    
    def generate_deployment_framework(self, context, strategy):
        # 1. Build strategy-specific prompt
        # 2. Call Gemini API
        # 3. Parse JSON response
        # 4. Return DeploymentPlan components
        pass
    
    def translate_status(self, log, audience):
        # 1. Create audience-specific prompt
        # 2. Call Gemini API
        # 3. Extract key takeaways
        # 4. Return audience-appropriate summary
        pass
```

**Fallback Mechanism**:
- If API fails or key not configured, system uses intelligent defaults
- No dependency on AI for core functionality
- AI enhances but doesn't block operations

## Data Flow Diagram

### Scenario 1: Generate Deployment Plan

```
User Request
    │
    ▼
POST /api/framework/generate
    │ DeploymentGenerationRequest
    ▼
┌─────────────────────────────┐
│ DeploymentController        │
│ validates input             │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│ DeploymentService           │
│ calls LLM                   │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│ LLMService                  │
│ calls Gemini API            │
└────────────┬────────────────┘
             │
             ▼
    ┌────────────────┐
    │ Response JSON  │
    └────────┬───────┘
             │
             ▼
┌─────────────────────────────┐
│ DeploymentService           │
│ parses & creates            │
│ DeploymentPlan object       │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│ In-Memory Store             │
│ (or Database in prod)       │
└────────────┬────────────────┘
             │
             ▼
    ┌────────────────┐
    │ Return JSON    │
    │ (Pydantic)     │
    └────────────────┘
             │
             ▼
      Dashboard Displays
```

### Scenario 2: Display Deployment with Audience Lens Toggle

```
Dashboard Loads
    │
    ▼
GET /api/deployments/REL-123
    │
    ▼
DeploymentController
    │
    ▼
DeploymentService.get_deployment()
    │
    ▼
Return DeploymentPlan JSON
    │
    ▼
Frontend Receives:
├── deployment.lens_data.business
│   ├── summary (executive summary)
│   ├── critical_milestone
│   ├── impact_narrative
│   └── risk_narrative
└── deployment.lens_data.technical
    ├── summary (technical status)
    ├── critical_milestone
    ├── execution_log_excerpt
    └── diagnostics
    │
    ▼
┌──────────────────────────┐
│ AudienceLensToggle       │
│ renders toggle button    │
└──────────┬───────────────┘
           │
    ┌──────┴──────┐
    ▼             ▼
Business View  Technical View
(high-level)   (diagnostic)
```

## Type Safety & Validation

All data is validated using Pydantic at:

1. **Inbound**: API request validation
2. **Process**: Service layer transformations
3. **Outbound**: Response serialization

**Benefits**:
- Type hints throughout codebase
- Automatic OpenAPI documentation
- Validation errors caught early
- IDE autocomplete support

## State Management (Frontend)

```typescript
// App State
interface AppState {
  audience: 'business' | 'technical'  // Audience lens toggle
  deployment: DeploymentPlan | null   // Loaded deployment
  loading: boolean
  error: string | null
}

// Components receive appropriate data
<AudienceLensToggle audience={audience} onChange={setAudience} />
<Dashboard deployment={deployment} audience={audience} />
```

## Scalability Considerations

### Current (Development)
- In-memory deployment storage
- Single FastAPI process
- No caching

### Production Ready
- PostgreSQL persistence
- Redis caching for deployments
- Gunicorn with multiple workers
- Load balancer for horizontal scaling
- CDN for frontend assets

### Enterprise Scale
- Multi-region deployment
- Sharded database
- Message queue for async jobs
- Distributed tracing (Jaeger)
- Centralized logging (ELK)

## Security Model

### API Layer
- CORS configuration (allow only trusted origins)
- Rate limiting per endpoint
- Input validation (Pydantic)
- Error messages don't leak internals

### Data Layer
- Sensitive fields (API keys) in environment variables
- No PII in logs
- HTTPS enforced in production

### Frontend
- Content Security Policy headers
- XSS protection (React auto-escapes)
- CSRF tokens for state-changing requests

## Testing Strategy

### Backend
- **Unit Tests**: Service layer logic
- **Integration Tests**: API endpoints + services
- **Schema Tests**: Pydantic model validation

### Frontend
- **Component Tests**: Individual component rendering
- **Integration Tests**: Dashboard with mock API
- **E2E Tests**: Full user flows

## Deployment Pipeline

```
Code Push
    │
    ▼
GitHub Actions
    ├─ Run Tests
    ├─ Lint Check
    ├─ Type Check
    ├─ Build Frontend
    ├─ Build Backend Image
    │
    ▼
Deploy to Staging
    │
    ▼
Run E2E Tests
    │
    ▼
Manual Approval
    │
    ▼
Deploy to Production
```

## Monitoring & Observability

### Backend Metrics
- Request latency (p50, p95, p99)
- Error rates
- LLM API call success rate
- Database query performance

### Frontend Metrics
- Page load time
- Time to interactive
- Error tracking
- User session analytics

### Logging
- Structured JSON logs (ECS format)
- Log aggregation (CloudWatch/ELK)
- Alert thresholds for errors

---

This architecture prioritizes:
- **Modularity**: Easy to add/remove components
- **Extensibility**: Plugin system for integrations
- **Type Safety**: Pydantic + TypeScript validation
- **User Experience**: Dual-lens interface
- **Reliability**: Fallback mechanisms throughout
