# Release & Deployment Command Center

> An AI-powered, modular deployment orchestration platform designed for complex system rollouts.

<div align="center">

[![Python](https://img.shields.io/badge/Python-50.8%25-3776ab?style=for-the-badge&logo=python)](backend/)
[![TypeScript](https://img.shields.io/badge/TypeScript-44.2%25-3178c6?style=for-the-badge&logo=typescript)](frontend/)
[![Shell](https://img.shields.io/badge/Shell-2%25-4EAA25?style=for-the-badge&logo=gnu-bash)](scripts/)
[![Batchfile](https://img.shields.io/badge/Batchfile-2%25-555555?style=for-the-badge)](scripts/)

**[Quick Start](#quick-start) • [Architecture](#architecture) • [Features](#key-features) • [API Docs](#api-endpoints)**

</div>

---

## 📊 Language Composition

```
Python       ████████████████████░░░░░░░░░░░░░  50.8%
TypeScript   ██████████████████░░░░░░░░░░░░░░░░ 44.2%
Shell        ██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  2.0%
Batchfile    ██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  2.0%
Other        █░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  1.0%
```

---

## 🎯 Overview

The **Release & Deployment Command Center** is a production-ready MVP for managing complex deployments across enterprise systems.

### ✨ Key Capabilities

<table>
<tr>
<td width="50%">

**🤖 AI-Optimized Planning**
Uses Gemini API to generate hyper-scrutinized deployment frameworks

</td>
<td width="50%">

**👁️ Dual-Lens Dashboard**
Executive (business) and Technical (diagnostic) views with audience-aware toggle

</td>
</tr>
<tr>
<td>

**📝 Real-Time Status Translation**
Converts raw technical logs into tailored audience-appropriate narratives

</td>
<td>

**🔌 Plugin-Ready Architecture**
Modular adapter design for Jira, ServiceNow, GitHub, and custom data sources

</td>
</tr>
<tr>
<td>

**📋 Unified Data Contract**
All data flows through standardized JSON schemas for seamless integration

</td>
<td>

**📊 Smart Visualizations**
Color-coded status blocks, milestone timelines, and readiness checklists

</td>
</tr>
</table>

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Release Command Center Stack                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌─────────────────┐        ┌──────────────────┐        ┌─────────┐ │
│  │ Upstream Feeds  │        │ Core Orchestrator│        │ Frontend│ │
│  ├─────────────────┤        ├──────────────────┤        ├─────────┤ │
│  │ • Jira          │        │ • FastAPI        │        │ • Next.js
│  │ • DevOps        │───────→│ • Gemini AI      │───────→│ • React
│  │ • ServiceNow    │ JSON   │ • LLM Service    │ JSON   │ • TailwindCSS
│  │ • Manual Upload │        │ • Deployment Svc │        │ • Interactive
│  └─────────────────┘        └─────────┬────────┘        │   Dashboards
│                                        │                 └─────────┘
│                                        ▼
│                            ┌──────────────────────┐
│                            │   Plug-In Adaptors   │
│                            │  (Schema Mapping)    │
│                            └──────────────────────┘
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📂 Project Structure

<details open>
<summary><b>📁 Directory Layout</b></summary>

```
release-command-center/
├── 🐍 backend/                           # FastAPI Python backend
│   ├── app/
│   │   ├── schemas/
│   │   │   └── deployment.py             # Pydantic models (unified contract)
│   │   ├── services/
│   │   │   ├── llm_service.py            # Gemini API integration
│   │   │   └── deployment_service.py     # Business logic
│   │   ├── controllers/
│   │   │   └── deployment_controller.py  # REST API endpoints
│   │   └── adapters/                     # Plugin system
│   ├── main.py                           # FastAPI app entry
│   ├── requirements.txt
│   └── .env.example
│
├── 🎨 frontend/                          # Next.js + TailwindCSS
│   ├── src/
│   │   ├── components/
│   │   │   ├── AudienceLensToggle.tsx    # Business/Technical switch
│   │   │   ├── StatusBlock.tsx           # 🟢🟡🔴 Status indicators
│   │   │   ├── MetricsOverview.tsx       # KPI dashboards
│   │   │   ├── ReadinessChecklist.tsx    # Go/No-Go gates
│   │   │   ├── MilestoneTimeline.tsx     # Deployment timeline
│   │   │   ├── OKRSummary.tsx            # OKR tracking
│   │   │   └── NarrativeLens.tsx         # Business/Technical narratives
│   │   ├── lib/
│   │   │   ├── api.ts                    # API client
│   │   │   ├── card.tsx, badge.tsx       # UI primitives
│   │   │   ├── switch.tsx, progress.tsx  # Interactive components
│   │   │   └── hooks/                    # Custom React hooks
│   │   ├── pages/
│   │   │   ├── index.tsx                 # Main dashboard
│   │   │   └── _app.tsx
│   │   └── styles/globals.css
│   ├── package.json
│   ├── tailwind.config.ts
│   └── .env.local.example
│
├── 🔌 plug-ins/                          # Adapter ecosystem
│   ├── adapter_template.py               # Interface base class
│   ├── jira_adapter.py                   # Jira integration
│   ├── servicenow_adapter.py             # ServiceNow integration
│   ├── github_adapter.py                 # GitHub integration
│   └── README.md
│
└── 📚 README.md (this file)
```

</details>

---

## 🚀 Quick Start

### Prerequisites

| Requirement | Version |
|---|---|
| **Python** | 3.10+ |
| **Node.js** | 18+ |
| **Google Gemini API** | (optional; fallback mode available) |

### 1️⃣ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Start server
python main.py
```

**Backend URL:** http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### 2️⃣ Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.local.example .env.local
# Edit if needed (default: localhost:8000)

# Start development server
npm run dev
```

**Frontend URL:** http://localhost:3000

### 3️⃣ Generate Your First Deployment Plan

The dashboard auto-generates a sample deployment on first load. Or trigger via API:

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

---

## ✨ Key Features

### 🎛️ 1. Framework Generation Endpoint
**`POST /api/framework/generate`**

Generates comprehensive deployment frameworks using Gemini AI.

| Input | Description |
|-------|---|
| `deployment_context` | What's being deployed (e.g., "Core Banking Migration") |
| `strategy` | `"industry-standard"` or `"ai-optimized"` |
| `system_name` | System identifier |
| `estimated_go_live` | Target go-live timestamp |

| Output | Description |
|--------|---|
| **Milestones** | Runbook steps with dependencies |
| **Checklists** | Readiness gates and validations |
| **OKRs/KPIs** | Quantifiable success metrics |
| **Narratives** | Business & technical summaries |

### 📊 2. Status Translation Endpoint
**`POST /api/status/translate`**

Converts raw technical logs into audience-tailored narratives.

| Input | Type |
|-------|------|
| `execution_log` | Raw technical status/logs |
| `target_audience` | `"business-descriptive"` or `"technical-diagnostic"` |

**Output:** Translated summary + key takeaways + recommended actions

### 🎨 3. Interactive Dashboard Components

#### 🎚️ Audience Lens Toggle
Switch between **Business** and **Technical** views:
- 📈 **Business:** High-level milestones, impact narratives, status indicators
- 🔧 **Technical:** Diagnostic logs, error stacks, system metrics

#### 📊 Key Metrics Cards
- **Deployment Progress:** % complete
- **Gate Readiness:** Go/No-Go status
- **Risk Index:** Change failure rate prediction
- **OKR Alignment:** Objective tracking

#### 🟢🟡🔴 Status Visualizations
- Color-coded status blocks
- Real-time timeline progress
- Interactive readiness checklist
- Milestone breakdown

---

## 📋 Data Model

### Unified JSON Contract

```json
{
  "releaseId": "REL-2026-NXTGEN",
  "systemName": "Enterprise ERP Cloud Rollout",
  "currentStatus": "AMBER",
  "deploymentProgress": 65,
  "lensData": {
    "business": {
      "summary": "Data migration 15 mins behind schedule. No impact to 6 AM go-live.",
      "criticalMilestone": "Financial Ledger Cutover",
      "businessImpact": "Revenue systems operational; customer sign-ups unaffected"
    },
    "technical": {
      "summary": "Postgres index on 'ledger_entries' stalling; lock contention detected.",
      "criticalMilestone": "Step 4.2.1 - Execute db_migration_v4.sql",
      "diagnostics": "Query plan shows sequential scan; recommend parallel execution"
    }
  },
  "readinessGates": [
    { "gateName": "Pre-Deployment Sanity", "status": "PASSED", "timestamp": "2026-05-28T08:15Z" },
    { "gateName": "Data Sync Verification", "status": "IN_PROGRESS", "progress": 78 },
    { "gateName": "Business Sign-Off", "status": "PENDING" }
  ],
  "okrs": {
    "objective": "Zero-Downtime Customer-Facing Cutover",
    "kr1_max_downtime_minutes": 0,
    "kr2_change_failure_rate": 0.0,
    "kr3_stakeholder_satisfaction": 95
  },
  "milestones": [
    {
      "id": "M1",
      "title": "Data Backup & Validation",
      "status": "COMPLETED",
      "progress": 100,
      "steps": [...]
    }
  ]
}
```

---

## 🔌 Plugin System

### Creating a Custom Adapter

**Step 1:** Inherit from `AdapterInterface`

```python
from plug-ins.adapter_template import AdapterInterface

class CustomAdapter(AdapterInterface):
    async def authenticate(self, credentials):
        """Connect to external service"""
        pass
    
    async def fetch_deployment_data(self, release_id):
        """Retrieve deployment data"""
        pass
    
    def map_to_deployment_plan(self, raw_data):
        """Transform to unified schema"""
        pass
```

**Step 2:** Implement core methods
- `authenticate()`: Establish connection
- `fetch_deployment_data()`: Pull data
- `map_to_deployment_plan()`: Schema conversion

**Step 3:** Register in backend

```python
# In app/controllers/deployment_controller.py
adapter = CustomAdapter(config)
deployment_data = adapter.map_to_deployment_plan(raw_data)
```

### 🎯 Pre-built Templates

| Adapter | Maps | Output |
|---------|------|--------|
| **JiraAdapter** | Epics → Milestones | Stories → Runbook steps |
| **ServiceNowAdapter** | Change Requests → Deployment plans | Tasks → Checklist items |
| **GitHubActionsAdapter** | Workflow runs → Milestones | Jobs → Status blocks |

📖 See [plug-ins/README.md](plug-ins/README.md) for detailed examples.

---

## 📡 API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| `POST` | `/api/framework/generate` | Generate AI-powered deployment plan |
| `POST` | `/api/status/translate` | Convert logs to audience narratives |
| `GET` | `/api/deployments/{release_id}` | Retrieve specific deployment |
| `GET` | `/api/deployments` | List all deployments |
| `GET` | `/api/deployments/{release_id}/timeline` | Get milestone timeline |
| `GET` | `/health` | Health check / readiness |

---

## ⚙️ Configuration

### Backend Environment Variables

```env
# Core API
GEMINI_API_KEY=your_gemini_api_key_here
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG=True

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:8000

# Database (future)
DATABASE_URL=postgresql://user:pass@localhost/dbname
```

### Frontend Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_ENABLE_ANALYTICS=true
```

---

## 🏭 Production Considerations

| Component | Recommendation |
|-----------|---|
| **Database** | PostgreSQL for persistence (currently: in-memory) |
| **Authentication** | OAuth2/JWT for multi-tenant access control |
| **Deployment** | Docker + Kubernetes for containerized rollouts |
| **Monitoring** | DataDog/New Relic for observability |
| **Rate Limiting** | API throttling for multi-user scenarios |
| **Caching** | Redis for deployment plan caching |
| **Logging** | ELK stack for centralized log aggregation |

---

## 🧪 Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests  
cd frontend
npm run test
```

### Type Checking

```bash
# Frontend TypeScript validation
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

---

## 📊 Deployment Workflow

```
┌─────────────┐
│   Trigger   │  API call or manual trigger
└──────┬──────┘
       │
       ▼
┌──────────────────┐
│ AI Framework Gen │  Gemini creates deployment plan
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Readiness Check  │  Validate pre-conditions
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Status Tracking  │  Real-time execution monitoring
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Status Xlattion  │  Convert logs to narratives
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│ Dashboard Update │  UI reflects current state
└──────────────────┘
```

---

## 🤝 Support & Contributing

Found a bug? Have a feature idea? Contributions are welcome!

1. 📖 Check [existing GitHub issues](../../issues)
2. 🐛 Create detailed bug reports with reproduction steps
3. 🚀 Submit PRs with clear descriptions and test coverage

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

---

## 📞 Contact

**Release Program Management Team**

- 📧 Email: release-management@company.com
- 💬 Slack: #deployment-command-center
- 🔗 Repo: [GitHub](https://github.com/gowthamganesanamibikapthy/release-command-center)

---

## 🛠️ Built With

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?style=flat-square&logo=fastapi)
![Next.js](https://img.shields.io/badge/Next.js-14-black?style=flat-square&logo=next.js)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3-38B2AC?style=flat-square&logo=tailwind-css)
![Google AI](https://img.shields.io/badge/Google_AI-Gemini-4285F4?style=flat-square&logo=google)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?style=flat-square&logo=python)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178c6?style=flat-square&logo=typescript)

</div>

---

<div align="center">

⭐ **Found this useful? Star the repo!** ⭐

Made with ❤️ by the Release Management Team

</div>
