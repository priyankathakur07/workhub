from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.modules.projects import service
from app.modules.projects.schemas import (
    ProjectCreate,
    ProjectMemberCreate,
    ProjectUpdate,
    ProjectResponse,
)
from app.modules.users.models import User


router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


@router.post("/", response_model=ProjectResponse)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return service.create_project(
            db,
            project_data,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error)
        )


@router.post("/{project_id}/members")
def add_project_member(
    project_id: int,
    member_data: ProjectMemberCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return service.add_project_member(
            db,
            project_id,
            member_data.user_id,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error)
        )


@router.get(
    "/my-projects",
    response_model=list[ProjectResponse]
)
def get_my_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return service.get_my_projects(
            db,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error)
        )


@router.get(
    "/{project_id}",
    response_model=ProjectResponse
)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return service.get_project(
            db,
            project_id,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error)
        )


@router.put(
    "/{project_id}",
    response_model=ProjectResponse
)
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return service.update_project(
            db,
            project_id,
            project_data,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error)
        )


@router.delete("/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        return service.delete_project(
            db,
            project_id,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=403,
            detail=str(error)
        )