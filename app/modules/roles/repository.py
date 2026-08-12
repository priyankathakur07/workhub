from sqlalchemy.orm import Session

from app.modules.roles.models import Role


def get_role_by_id(db: Session, role_id: int):
    return db.query(Role).filter(Role.id == role_id).first()