# Release & Deployment Command Center

> An AI-powered, modular deployment orchestration platform designed for complex system rollouts.

## Overview

The **Release & Deployment Command Center** is a production-ready MVP for managing complex deployments across enterprise systems. It features:

- **AI-Optimized Planning**: Uses Gemini API to generate hyper-scrutinized deployment frameworks
- **Dual-Lens Dashboard**: Executive (business) and Technical (diagnostic) views with audience-aware toggle
- **Real-Time Status Translation**: Converts raw technical logs into tailored audience-appropriate narratives
- **Plugin-Ready Architecture**: Modular adapter design for Jira, ServiceNow, GitHub, and custom data sources
- **Unified Data Contract**: All data flows through standardized JSON schemas for seamless integration

## Architecture

```
[Upstream Data Feeds]           [Core AI Orchestrator]          [UI Consumption Layer]
┌───────────────────┐           ┌────────────────────┐          ┌────────────────────┐
│  Jira / DevOps    │ ──JSON──> │  FastAPI Backend   │ ──JSON──> │ Next.js Front-End  │
│  ServiceNow       │           │  (Gemini Powered)  │          │ (Audience Toggle:  │
│  Manual Upload    │           └─────────┬──────────┘          │ Business vs. Tech) │
└───────────────────┘                     │                     └────────────────────┘
                                          ▼
                               ┌────────────────────┐
                               │  Plug-In Adaptors  │
                               │  (Schema Mapping)  │
                               └────────────────────┘
```

## Project Structure

```
release-command-center/
├── backend/                           # FastAPI backend
│   ├── app/
│   │   ├── schemas/deployment.py      # Pydantic models (unified data contract)
│   │   ├── services/
│   │   │   ├── llm_service.py         # Gemini API integration
│   │   │   └── deployment_service.py  # Business logic
│   │   ├── controllers/
│   │   │   └── deployment_controller.py   # API endpoints
│   │   └── adapters/                  # Plugin layer
│   ├── main.py                        # FastAPI app entry point
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/                          # Next.js + TailwindCSS frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── AudienceLensToggle.tsx     # Business/Technical switch
│   │   │   ├── StatusBlock.tsx            # Green/Amber/Red status
│   │   │   ├── MetricsOverview.tsx        # KPI cards
│   │   │   ├── ReadinessChecklist.tsx     # Go/No-Go gates
│   │   │   ├── MilestoneTimeline.tsx      # Deployment steps
│   │   │   ├── OKRSummary.tsx             # OKR tracking
│   │   │   └── NarrativeLens.tsx          # Business/Technical narratives
│   │   ├── lib/
│   │   │   ├── api.ts                 # API client
│   │   │   ├── card.tsx, badge.tsx, switch.tsx  # UI primitives
│   │   │   └── progress.tsx
│   │   ├── pages/
│   │   │   ├── index.tsx              # Main dashboard
│   │   │   └── _app.tsx
│   │   └── styles/globals.css
│   ├── package.json
│   ├── tailwind.config.ts
│   └── .env.local.example
│
├── plug-ins/                          # Adapter templates
│   ├── adapter_template.py            # Interface for all adapters
│   └── README.md
│
└── README.md (this file)
```

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- Google Gemini API key (optional; fallback mode available)

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Start server
python main.py
```

Backend runs at: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/health`

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.local.example .env.local
# Edit if needed (default points to localhost:8000)

# Start development server
npm run dev
```

Frontend runs at: `http://localhost:3000`

### 3. Generate Your First Deployment Plan

The dashboard auto-generates a sample deployment on first load. Alternatively, trigger via API:

```bash
curl -X POST http://localhost:8000/api/framework/generate \
  -H "Content-Type: application/json" \
  -d '{
    "deployment_context": "Enterprise ERP Cloud Rollout",
    "strategy": "industry-standard",
    "system_name": "Core Banking System",
    "estimated_go_live": "2026-05-29T09:00:00Z",
    "owner_email": "release-manager@company.com"
  }'
```

## Key Features

### 1. **Framework Generation Endpoint** (`/api/framework/generate`)

Generates a comprehensive, granular deployment framework using Gemini AI.

**Input:**
- `deployment_context`: What's being deployed (e.g., "Core Banking Migration")
- `strategy`: `"industry-standard"` or `"ai-optimized"`
- `system_name`: Name of the system
- `estimated_go_live`: Target go-live timestamp

**Output:**
- Milestones with runbook steps
- Readiness checklists
- OKRs/KPIs
- Business and technical lens narratives

### 2. **Status Translation Endpoint** (`/api/status/translate`)

Converts raw technical logs into audience-tailored narratives.

**Input:**
- `execution_log`: Raw technical status/logs
- `target_audience`: `"business-descriptive"` or `"technical-diagnostic"`

**Output:**
- Translated summary
- Key takeaways
- Recommended actions

### 3. **Dashboard Components**

#### Audience Lens Toggle
- Switches between Business and Technical views
- Business: High-level milestones, impact narratives, green/amber/red status
- Technical: Diagnostic logs, error stacks, system metrics

#### Key Metrics
- Deployment Progress (%)
- Go/No-Go Gate Readiness (%)
- Change Failure Risk
- OKR alignment tracking

#### Status Visualizations
- Color-coded blocks (Green/Amber/Red)
- Milestone timeline with step-by-step progress
- Real-time readiness checklist

## Data Model

### Unified JSON Contract

```json
{
  "releaseId": "REL-2026-NXTGEN",
  "systemName": "Enterprise ERP Cloud Rollout",
  "currentStatus": "AMBER",
  "lensData": {
    "business": {
      "summary": "Data migration phase running 15 mins behind. No impact to 6 AM customer go-live.",
      "criticalMilestone": "Financial Ledger Cutover"
    },
    "technical": {
      "summary": "Postgres index creation on 'ledger_entries' stalling due to lock contention.",
      "criticalMilestone": "Step 4.2.1 - Execute db_migration_v4.sql"
    }
  },
  "readinessGates": [
    { "gateName": "Pre-Deployment Sanity", "status": "PASSED" },
    { "gateName": "Data Sync Verification", "status": "IN_PROGRESS" },
    { "gateName": "Business Sign-Off", "status": "PENDING" }
  ],
  "okrs": {
    "objective": "Zero-Downtime Customer Facing Cutover",
    "kr1_max_downtime_minutes": 0,
    "kr2_change_failure_rate": 0.0
  }
}
```

## Plugin System

### Creating a Custom Adapter

1. **Inherit from AdapterInterface**
   ```python
   from plug-ins.adapter_template import AdapterInterface
   
   class CustomAdapter(AdapterInterface):
       async def authenticate(self, credentials):
           pass
       
       async def fetch_deployment_data(self, release_id):
           pass
       
       def map_to_deployment_plan(self, raw_data):
           pass
   ```

2. **Implement three methods:**
   - `authenticate()`: Connect to external service
   - `fetch_deployment_data()`: Retrieve data
   - `map_to_deployment_plan()`: Transform to unified schema

3. **Register in backend:**
   ```python
   # In app/controllers/deployment_controller.py
   adapter = CustomAdapter(config)
   deployment_data = adapter.map_to_deployment_plan(raw_data)
   ```

### Pre-built Templates

- **JiraAdapter**: Maps Jira epics → Milestones, stories → Runbook steps
- **ServiceNowAdapter**: Maps Change Requests → Deployment plans
- **GitHubActionsAdapter**: Maps workflow runs → Milestones

See [plug-ins/README.md](plug-ins/README.md) for details.

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/framework/generate` | Generate deployment plan using AI |
| POST | `/api/status/translate` | Translate logs to audience narratives |
| GET | `/api/deployments/{release_id}` | Retrieve specific deployment |
| GET | `/api/deployments` | List all deployments |
| GET | `/health` | Health check |

## Configuration

### Backend Environment Variables

```env
GEMINI_API_KEY=your_gemini_api_key_here
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG=True
CORS_ORIGINS=http://localhost:3000,http://localhost:8000
```

### Frontend Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Production Considerations

- **Database**: Currently uses in-memory storage. Replace with PostgreSQL for persistence.
- **Authentication**: Add OAuth2/JWT for multi-tenant access control.
- **Deployment**: Use Docker + Kubernetes for containerized deployment.
- **Monitoring**: Integrate with DataDog/New Relic for observability.
- **Rate Limiting**: Add API rate limiting for multi-user scenarios.

## Development

### Running Tests

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm run test
```

### Type Checking

```bash
# Frontend
cd frontend
npm run type-check
```

### Build for Production

```bash
# Backend
cd backend
pip install gunicorn
gunicorn -w 4 main:app

# Frontend
cd frontend
npm run build
npm start
```

## Support & Contributing

For issues, feature requests, or to contribute:

1. Check existing GitHub issues
2. Create detailed bug reports with reproduction steps
3. Submit PRs with clear descriptions and test coverage

## License

MIT License - See LICENSE file for details.

## Contact

**Release Program Management Team**
- Email: release-management@company.com
- Slack: #deployment-command-center

---

**Built with:** FastAPI, Next.js, TailwindCSS, Google Generative AI
