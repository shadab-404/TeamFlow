
from fastapi import FastAPI

from app.database import engine, Base
from app.models.task import Task
from app.routers.tasks import router as tasks_router
from app.models.user import User
from app.routers.auth import router as auth_router

app = FastAPI(
    title="TeamFlow API",
    description="Team management backend",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(tasks_router)
app.include_router(auth_router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "TeamFlow backend is running"
    }


@app.get("/")
def home():
    return {
        "message": "Welcome to TeamFlow API"
    }

