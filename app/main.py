from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)


@app.get("/")
def root():
    return {"message": "WorkHub API is running"}


@app.get("/db-test")
def database_test(db: Session = Depends(get_db)):
    return {"message": "Database session is working"}