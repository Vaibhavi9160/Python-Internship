# TaskFlow Pro - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Prerequisites
- Python 3.10+
- PostgreSQL (or use Docker)
- Node.js 16+ (optional for local frontend development)
- Docker & Docker Compose (for full stack)

---

## Option 1: Local Development (Recommended for Development)

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export SECRET_KEY="your-super-secret-key-here"
export DATABASE_URL="postgresql://user:password@localhost:5432/taskflow_db"

# Run database migrations (if needed)
# alembic upgrade head

# Start the server
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: **http://localhost:8000**
- Swagger Documentation: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Frontend Setup (Requires Node.js)

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at: **http://localhost:5173**

---

## Option 2: Docker Compose (Recommended for Full Stack Testing)

```bash
# Navigate to infrastructure directory
cd infrastructure

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Services will be available at:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432

---

## 🧪 Running Tests

### Backend Tests

```bash
cd backend
source venv/bin/activate

# Run all tests
SECRET_KEY=test-secret-key DATABASE_URL='sqlite:///./test.db' python -m pytest -q

# Run specific test file
pytest tests/test_auth.py -v

# Run with coverage report
pytest --cov=src tests/
```

**Expected Result**: ✅ 34/34 tests passing (89% coverage)

---

## 🔑 Demo Credentials

### Create a Test Account

Once the application is running, register at the login page or use the API:

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Demo User",
    "email": "demo@example.com",
    "password": "DemoPassword123!"
  }'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "demo@example.com",
    "password": "DemoPassword123!"
  }'
```

---

## 📋 Project Features

### User Management
- ✅ Register with email
- ✅ Secure login
- ✅ Profile management
- ✅ Account deletion

### Project Management
- ✅ Create projects
- ✅ View all projects
- ✅ Update project details
- ✅ Delete projects (owner only)

### Task Management
- ✅ Create tasks in projects
- ✅ Set task status (todo, in_progress, completed)
- ✅ Update tasks
- ✅ Delete tasks
- ✅ View task details

---

## 🔍 API Usage Examples

### Authentication

```bash
# Login and get token
TOKEN=$(curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password"}' \
  | jq -r '.access_token')

echo $TOKEN  # Your JWT token
```

### Projects

```bash
# Create a project
curl -X POST http://localhost:8000/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Project",
    "description": "Project description"
  }'

# List all projects
curl http://localhost:8000/projects/

# Get project by ID
curl http://localhost:8000/projects/1
```

### Tasks

```bash
# Create a task
curl -X POST http://localhost:8000/tasks/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Task Title",
    "description": "Task description",
    "status": "todo",
    "project_id": 1
  }'

# List all tasks
curl http://localhost:8000/tasks/

# Update task status
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

---

## 🐛 Troubleshooting

### PostgreSQL Connection Issues

```bash
# Check if PostgreSQL is running
psql --version

# Connect to database
psql -U taskflow -d taskflow_db -h localhost

# If using Docker Compose
docker-compose exec postgres psql -U taskflow -d taskflow_db
```

### Backend Won't Start

```bash
# Verify SECRET_KEY is set
echo $SECRET_KEY

# Check Python version
python --version  # Should be 3.10+

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Frontend Won't Load

```bash
# Check if backend is running
curl http://localhost:8000/health

# Check browser console for errors
# Clear browser cache and hard refresh (Ctrl+Shift+R)

# Check VITE_API_URL environment variable
echo $VITE_API_URL
```

### Docker Compose Issues

```bash
# View logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs postgres

# Rebuild images
docker-compose down
docker-compose up -d --build

# Clean up
docker-compose down -v  # Removes volumes
```

---

## 📚 Documentation

For detailed information, see:

- **[API Documentation](../docs/api.md)** - All endpoints and parameters
- **[Architecture Guide](../docs/architecture.md)** - System design
- **[Development Guide](../docs/development.md)** - Developer setup
- **[Deployment Guide](../docs/deployment.md)** - Production deployment
- **[User Guide](../docs/user-guide.md)** - Feature walkthrough

---

## ✅ Verification Checklist

After starting the application, verify:

- [ ] Backend starts at http://localhost:8000
- [ ] Frontend loads at http://localhost:5173
- [ ] Swagger docs available at http://localhost:8000/docs
- [ ] Can register new user via `/auth/register`
- [ ] Can login with credentials via `/auth/login`
- [ ] Can access `/users/me` with valid token (should return 200)
- [ ] Can create project at `/projects/` (should return 201)
- [ ] Can create task at `/tasks/` (should return 201)
- [ ] Health check passes at `/health`
- [ ] All 34 backend tests pass (pytest)

---

## 🆘 Support

If you encounter issues:

1. Check the logs: `docker-compose logs -f service-name`
2. Review the documentation in `/docs`
3. Run tests to verify setup: `pytest -v`
4. Verify environment variables are set correctly
5. Check database connectivity
6. Review error messages in API response

---

**TaskFlow Pro is ready to use! Start with Option 1 or 2 above.** 🚀
