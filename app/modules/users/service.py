from sqlalchemy.orm import Session

from app.modules.users import repository
from app.modules.users.models import User
from app.modules.users.schemas import UserCreate
from app.modules.roles import repository as role_repository
from app.core.security import hash_password


def create_user(db: Session, user_data: UserCreate):
    existing_user = repository.get_user_by_email(db, user_data.email)

    if existing_user:
        raise ValueError("Email already registered")

    role = role_repository.get_role_by_id(db, user_data.role_id)

    if not role:
        raise ValueError("Role not found")

    password_hash = hash_password(user_data.password)

    user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=password_hash,
        role_id=user_data.role_id,
    )

    return repository.create_user(db, user)