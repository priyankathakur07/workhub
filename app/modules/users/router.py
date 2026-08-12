from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.users.schemas import UserCreate
from app.modules.users import service


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/")
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        return service.create_user(db, user_data)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )