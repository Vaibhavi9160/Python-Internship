# API Reference

Base URL: http://localhost:8000

## Authentication

### Register
- POST /auth/register
- Body: { name, email, password }

### Login
- POST /auth/login
- Body: { email, password }
- Response: access_token, token_type, user

### Refresh token
- POST /auth/refresh
- Requires Authorization: Bearer <token>

## Users

- GET /users/
- GET /users/{user_id}
- PUT /users/{user_id}
- DELETE /users/{user_id}
- GET /users/me

## Projects

- POST /projects/
- GET /projects/
- GET /projects/{project_id}
- PUT /projects/{project_id}
- DELETE /projects/{project_id}

## Tasks

- POST /tasks/
- GET /tasks/
- GET /tasks/{task_id}
- PUT /tasks/{task_id}
- DELETE /tasks/{task_id}

## Health

- GET /health

## Status values

- todo
- in_progress
- completed
