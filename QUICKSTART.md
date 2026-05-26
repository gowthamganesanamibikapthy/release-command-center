# Release Command Center - Quick Start Guide

Welcome! This guide will get you up and running in **5 minutes**.

## 🚀 One-Command Setup (Windows)

```batch
setup.bat
```

Or for macOS/Linux:
```bash
bash setup.sh
```

This will:
1. Create Python virtual environment
2. Install backend dependencies
3. Install frontend dependencies
4. Create configuration files

## 📋 Manual Setup (if scripts don't work)

### Backend (Terminal 1)
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

**Backend is ready when you see:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Frontend (Terminal 2)
```bash
cd frontend
npm install
npm run dev
```

**Frontend is ready when you see:**
```
ready - started server on 0.0.0.0:3000
```

## 🌐 Access the Application

1. Open browser: **http://localhost:3000**
2. Dashboard loads automatically with sample deployment
3. Toggle "Business" ↔ "Technical" to see different views

## 📡 Try the API

Generate a new deployment plan:
```bash
curl -X POST http://localhost:8000/api/framework/generate \
  -H "Content-Type: application/json" \
  -d '{
    "deployment_context": "Database Migration - Production",
    "strategy": "industry-standard",
    "system_name": "Customer Analytics Platform",
    "estimated_go_live": "2026-05-30T06:00:00Z"
  }'
```

View all deployments:
```bash
curl http://localhost:8000/api/deployments
```

View API documentation:
```
http://localhost:8000/docs
```

## 🔑 Optional: Enable Gemini AI

The system works without AI (uses intelligent fallbacks), but to enable full AI-powered planning:

1. Get API key from [Google Cloud Console](https://console.cloud.google.com/)
2. Edit `backend/.env`:
   ```
   GEMINI_API_KEY=your_key_here
   ```
3. Restart backend

## 📚 Dashboard Features

### **Business View** (Executive Mode)
- High-level milestone summary
- Business impact narrative
- Green/Amber/Red status
- Go/No-Go gate readiness
- OKR tracking

### **Technical View** (Deep Diagnostic)
- Detailed runbook steps
- Technical diagnostic logs
- Error stack insights
- System metrics
- Implementation details

### **Toggle Switch**
Located prominently at top of dashboard - switch instantly between views.

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    RELEASE COMMAND CENTER                   │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  FRONTEND                          BACKEND                  │
│  ─────────────                     ────────                 │
│  • Next.js App                     • FastAPI                │
│  • TailwindCSS UI                  • Gemini AI              │
│  • Audience Lens Toggle            • Deployment Logic       │
│  • Live Dashboard                  • Status Translation     │
│                                                              │
│  ┌──────────────────┐              ┌──────────────────┐    │
│  │ Business View    │  ◄──────────► │ API Endpoints    │    │
│  │ Technical View   │              │ /framework/gen   │    │
│  │ Metrics          │              │ /status/translate│    │
│  │ Checklists       │              │ /deployments     │    │
│  └──────────────────┘              └──────────────────┘    │
│           ▲                                 ▲                │
│           └─────────────────────────────────┘                │
│                                                              │
│  UNIFIED JSON CONTRACT (DeploymentPlan Schema)              │
│  ─────────────────────────────────────────────              │
│  • Milestones with Steps                                    │
│  • Readiness Checklists                                     │
│  • OKRs/KPIs                                                │
│  • Business & Technical Narratives                          │
│                                                              │
│  PLUGIN LAYER (Future)                                      │
│  ─────────────────────                                      │
│  • Jira Adapter Template                                    │
│  • ServiceNow Adapter Template                              │
│  • GitHub Actions Adapter Template                          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## 🔧 Project Structure

```
release-command-center/
├── backend/                    FastAPI Application
│   ├── app/schemas/           Pydantic models (unified schema)
│   ├── app/services/          Business logic + LLM integration
│   ├── app/controllers/       API endpoints
│   ├── main.py               FastAPI entry point
│   └── requirements.txt       Python dependencies
│
├── frontend/                  Next.js Application
│   ├── src/components/        React components
│   ├── src/pages/            Pages (Dashboard)
│   ├── src/lib/              Utilities + API client
│   ├── package.json          Node dependencies
│   └── tsconfig.json         TypeScript config
│
├── plug-ins/                 Adapter templates
│   └── adapter_template.py   Interface for custom adapters
│
├── README.md                 Full documentation
├── DEPLOYMENT.md             Production deployment guide
└── setup.sh/bat              Quick setup scripts
```

## 🎯 Key Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/framework/generate` | Generate deployment plan using AI |
| POST | `/api/status/translate` | Translate logs to narratives |
| GET | `/api/deployments` | List all deployments |
| GET | `/api/deployments/{id}` | Get specific deployment |
| GET | `/health` | Health check |
| GET | `/docs` | Swagger API docs |

## 🧪 Test the Full Flow

1. **Generate a deployment**
   ```bash
   curl -X POST http://localhost:8000/api/framework/generate \
     -H "Content-Type: application/json" \
     -d '{"deployment_context": "Test Migration", "strategy": "industry-standard", "system_name": "Test System", "estimated_go_live": "2026-06-01T00:00:00Z"}'
   ```

2. **Copy the `release_id` from response**

3. **View in dashboard**
   - Go to http://localhost:3000
   - Click refresh if needed

4. **Translate a status update**
   ```bash
   curl -X POST http://localhost:8000/api/status/translate \
     -H "Content-Type: application/json" \
     -d '{"execution_log": "Database migration completed. 2.3GB transferred. 1200 records verified. Ready for cutover.", "target_audience": "business-descriptive"}'
   ```

## ⚙️ Configuration Files

### Backend (.env)
```env
GEMINI_API_KEY=your_api_key_here
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG=True
CORS_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🐛 Troubleshooting

**Backend won't start**
- Check Python 3.10+ installed: `python --version`
- Delete venv and rebuild: `rm -rf backend/venv`
- Run: `python -m venv backend/venv && source backend/venv/bin/activate && pip install -r backend/requirements.txt`

**Frontend connection error**
- Ensure backend is running on 8000
- Check CORS_ORIGINS in backend/.env includes `http://localhost:3000`
- Try: `curl http://localhost:8000/health`

**Dependencies installation slow**
- Use faster pip: `pip install --upgrade pip setuptools wheel`
- For npm: `npm install --legacy-peer-deps`

## 📖 Next Steps

1. ✅ Run the application
2. 📖 Read [README.md](README.md) for full documentation
3. 🔌 Explore plugin templates in `plug-ins/`
4. 🚀 Set up production deployment using [DEPLOYMENT.md](DEPLOYMENT.md)
5. 🔑 Add Gemini API key for AI-powered planning

## 💡 Pro Tips

- **Business View Best For**: Executive briefings, board reports, stakeholder updates
- **Technical View Best For**: Deep debugging, step-by-step execution, error diagnostics
- **Toggle Instantly**: Switch views mid-deployment for on-the-fly decision making
- **Fallback Mode**: Works perfectly without Gemini API (uses intelligent defaults)
- **Status Translation**: Paste any technical log, get automatic narrative generation

## 📞 Support

- Issues? Check [DEPLOYMENT.md](DEPLOYMENT.md) troubleshooting section
- Questions? Review [README.md](README.md) for detailed documentation
- Want to contribute? Check GitHub issues

---

**You're all set! 🎉 Open http://localhost:3000 and start deploying with confidence.**
