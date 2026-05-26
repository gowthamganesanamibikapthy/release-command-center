# Release Command Center - Deployment Guide

This guide covers deployment, configuration, and operational best practices.

## Local Development

### Quick Start (5 minutes)

1. **Backend**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python main.py
   ```

2. **Frontend** (new terminal)
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

3. **Access Dashboard**
   - Browser: http://localhost:3000
   - API Docs: http://localhost:8000/docs

### With Gemini API (Optional)

1. Get API key from Google Cloud Console
2. Add to backend/.env:
   ```
   GEMINI_API_KEY=your_key_here
   ```
3. Restart backend

Without API key, the system uses intelligent fallback mode.

## Docker Deployment

### Build Images

```bash
# Backend
docker build -f backend/Dockerfile -t release-cc-backend:latest ./backend

# Frontend
docker build -f frontend/Dockerfile -t release-cc-frontend:latest ./frontend
```

### Run with Docker Compose

```bash
docker-compose up -d
```

Services:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## Production Checklist

- [ ] Environment variables configured
- [ ] Database migrated (PostgreSQL/MySQL)
- [ ] API rate limiting enabled
- [ ] HTTPS/TLS configured
- [ ] Monitoring/logging setup
- [ ] Backup strategy defined
- [ ] Load balancing configured
- [ ] Security audit completed

## Troubleshooting

**Q: Frontend can't connect to backend**
- Check CORS_ORIGINS in backend/.env
- Ensure backend is running on correct port
- Verify NEXT_PUBLIC_API_URL in frontend/.env.local

**Q: Gemini API errors**
- Verify API key is valid
- Check quota limits
- System uses fallback mode if errors occur

**Q: Dashboard shows "Loading..."**
- Open browser dev tools (F12)
- Check Network tab for API errors
- View backend logs for errors

## Scaling Considerations

- **Horizontal**: Add backend replicas behind load balancer
- **Caching**: Implement Redis for deployment caching
- **Database**: Use read replicas for performance
- **CDN**: Serve frontend assets from CDN
