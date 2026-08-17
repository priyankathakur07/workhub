from sqlalchemy.orm import Session

from app.modules.projects.models import Project
from app.modules.projects.project_members import ProjectMember
from app.modules.users.models import User

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def get_project_by_id(db: Session, project_id: int):
    return db.query(Project).filter(Project.id == project_id).first()

def get_projects_for_manager(
    db: Session,
    manager_id: int
):
    return (
        db.query(Project)
        .filter(Project.manager_id == manager_id)
        .all()
    )


def get_projects_for_developer(
    db: Session,
    user_id: int
):
    return (
        db.query(Project)
        .join(
            ProjectMember,
            Project.id == ProjectMember.project_id
        )
        .filter(ProjectMember.user_id == user_id)
        .all()
    )
def get_project_member(
    db: Session,
    project_id: int,
    user_id: int
):
    return (
        db.query(ProjectMember)
        .filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        )
        .first()
    )

def is_project_member(
    db: Session,
    project_id: int,
    user_id: int
):
    return (
        db.query(ProjectMember)
        .filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        )
        .first()
        is not None
    )
def create_project_member(
    db: Session,
    project_member: ProjectMember
):
    db.add(project_member)
    db.commit()
    db.refresh(project_member)
    return project_member


def create_project(db: Session, project: Project):
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

def update_project(
    db: Session,
    project: Project
):
    db.commit()
    db.refresh(project)
    return project

def delete_project(
    db: Session,
    project: Project
):
    db.delete(project)
    db.commit()