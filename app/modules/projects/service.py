from sqlalchemy.orm import Session

from app.modules.projects import repository
from app.modules.projects.models import Project
from app.modules.projects.schemas import (
    ProjectCreate,
    ProjectUpdate,
)
from app.modules.users.models import User
from app.modules.users.enums import UserRole
from app.modules.projects.project_members import ProjectMember
def add_project_member(
    db: Session,
    project_id: int,
    user_id: int,
    current_user: User
):
    project = repository.get_project_by_id(
        db,
        project_id
    )

    if not project:
        raise ValueError("Project not found")

    if current_user.role != UserRole.MANAGER:
        raise ValueError(
            "Only managers can add project members"
        )

    if project.manager_id != current_user.id:
        raise ValueError(
            "Only the project manager can add members"
        )

    user = repository.get_user_by_id(
        db,
        user_id
    )

    if not user:
        raise ValueError("User not found")

    if user.role != UserRole.DEVELOPER:
        raise ValueError(
            "Only developers can be added to projects"
        )

    existing_member = repository.get_project_member(
        db,
        project_id,
        user_id
    )

    if existing_member:
        raise ValueError(
            "User is already a project member"
        )

    project_member = ProjectMember(
        project_id=project_id,
        user_id=user_id
    )

    return repository.create_project_member(
        db,
        project_member
    )


def create_project(
    db: Session,
    project_data: ProjectCreate,
    current_user: User
):
    if current_user.role != UserRole.MANAGER:
        raise ValueError("Only managers can create projects")

    project = Project(
        name=project_data.name,
        description=project_data.description,
        manager_id=current_user.id,
    )

    return repository.create_project(db, project)

def get_my_projects(
    db: Session,
    current_user: User
):
    if current_user.role == UserRole.MANAGER:
        return repository.get_projects_for_manager(
            db,
            current_user.id
        )

    if current_user.role == UserRole.DEVELOPER:
        return repository.get_projects_for_developer(
            db,
            current_user.id
        )

    raise ValueError(
        "You do not have access to projects"
    )
def get_project(
    db: Session,
    project_id: int,
    current_user: User
):
    project = repository.get_project_by_id(
        db,
        project_id
    )

    if not project:
        raise ValueError("Project not found")

    if current_user.role == UserRole.MANAGER:
        if project.manager_id != current_user.id:
            raise ValueError(
                "You do not have access to this project"
            )

    elif current_user.role == UserRole.DEVELOPER:
        is_member = repository.is_project_member(
            db,
            project_id,
            current_user.id
        )

        if not is_member:
            raise ValueError(
                "You do not have access to this project"
            )

    else:
        raise ValueError(
            "You do not have access to projects"
        )

    return project

def update_project(
    db: Session,
    project_id: int,
    project_data: ProjectUpdate,
    current_user: User
):
    project = repository.get_project_by_id(
        db,
        project_id
    )

    if not project:
        raise ValueError("Project not found")

    if current_user.role == UserRole.ADMIN:
        pass

    elif current_user.role == UserRole.MANAGER:
        if project.manager_id != current_user.id:
            raise ValueError(
                "You can only update your own projects"
            )

    else:
        raise ValueError(
            "Developers cannot update projects"
        )

    if project_data.name is not None:
        project.name = project_data.name

    if project_data.description is not None:
        project.description = project_data.description

    return repository.update_project(
        db,
        project
    )

def delete_project(
    db: Session,
    project_id: int,
    current_user: User
):
    project = repository.get_project_by_id(
        db,
        project_id
    )

    if not project:
        raise ValueError("Project not found")

    if current_user.role == UserRole.ADMIN:
        pass

    elif current_user.role == UserRole.MANAGER:
        if project.manager_id != current_user.id:
            raise ValueError(
                "You can only delete your own projects"
            )

    else:
        raise ValueError(
            "Developers cannot delete projects"
        )

    repository.delete_project(db, project)

    return {
        "message": "Project deleted successfully"
    }