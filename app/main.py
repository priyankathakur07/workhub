from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db

from app.modules.users.router import router as users_router
from app.modules.auth.router import router as auth_router

# Load models so SQLAlchemy can register relationships
from app.modules.users.models import User
from app.modules.projects.models import Project
from app.modules.projects.project_members import ProjectMember
from app.modules.projects.router import router as projects_router


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)


app.include_router(users_router)
app.include_router(auth_router)
app.include_router(projects_router)


@app.get("/")
def root():
    return {
        "message": "WorkHub API is running"
    }


@app.get("/db-test")
def db_test(db: Session = Depends(get_db)):
    return {
        "message": "Database connection is working"
    }