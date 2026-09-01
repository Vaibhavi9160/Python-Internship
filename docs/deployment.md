# Deployment Guide

## Local deployment with Docker Compose

From the infrastructure directory:

```bash
docker compose up --build
```

This starts:
- PostgreSQL on port 5432
- FastAPI backend on port 8000
- React frontend on port 5173

## Environment variables

Backend:
- DATABASE_URL
- SECRET_KEY
- ALGORITHM
- ACCESS_TOKEN_EXPIRE_MINUTES

Frontend:
- VITE_API_URL (default: http://localhost:8000)

## Health checks

- Backend: http://localhost:8000/health
- Swagger UI: http://localhost:8000/docs
- Frontend: http://localhost:5173
