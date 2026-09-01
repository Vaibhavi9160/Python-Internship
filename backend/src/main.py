from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from .database import Base, engine
from .models.user import User
from .models.project import Project
from .models.task import Task
from .api.auth_routes import router as auth_router
from .api.users import router as users_router
from .api.projects import router as projects_router
from .api.tasks import router as tasks_router


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="TaskFlow Pro API",
    description="Project management platform API",
    version="1.0.0",
)

# Configure CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to TaskFlow Pro API",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health_check():
    """Check if the API and database are healthy."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e),
        }
