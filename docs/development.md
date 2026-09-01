# Development Guide

## Local backend setup

1. Open a terminal in the backend folder.
2. Activate the virtual environment:
   - `source venv/bin/activate`
3. Export environment variables:
   - `export DATABASE_URL='postgresql://taskflow:taskflow_password@localhost:5432/taskflow_db'`
   - `export SECRET_KEY='replace-with-a-long-random-secret'`
4. Start the API:
   - `uvicorn src.main:app --reload --host 0.0.0.0 --port 8000`

## Local frontend setup

1. Open a terminal in the frontend folder.
2. Install dependencies:
   - `npm install`
3. Start the dev server:
   - `npm run dev -- --host 0.0.0.0 --port 5173`

## Test commands

- Backend: `pytest`
- Frontend build: `npm run build`

## Docker Compose

From the infrastructure folder:

- `docker compose up --build`
- `docker compose down`
