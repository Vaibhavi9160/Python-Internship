# TaskFlow Pro Architecture

TaskFlow Pro is a full-stack project management application built with FastAPI on the backend and React + TypeScript on the frontend.

## Technical stack

- Backend: FastAPI, SQLAlchemy, PostgreSQL, JWT authentication
- Frontend: React, TypeScript, Vite, Zustand
- Infrastructure: Docker Compose, PostgreSQL container, frontend and backend container builds

## Core relationships

- User -> owns many projects
- Project -> owns many tasks
- Task -> belongs to exactly one project

## Data model

- User: id, name, email, password, created_at, updated_at
- Project: id, name, description, owner_id, created_at, updated_at
- Task: id, title, description, status, project_id, created_at, updated_at

## Runtime flow

1. Frontend sends API requests to the FastAPI backend.
2. Backend validates JWT auth and request payloads.
3. SQLAlchemy sessions execute database transactions against PostgreSQL.
4. API returns JSON responses to the frontend.
5. Frontend stores auth and project/task state in Zustand.
