from sqlalchemy.orm import Session

from app.modules.users import repository
from app.modules.users.models import User
from app.modules.users.schemas import UserCreate
from app.core.security import hash_password
from app.modules.users.enums import UserRole


def create_user(
    db: Session,
    user_data: UserCreate,
    current_user: User
):
    if current_user.role == UserRole.DEVELOPER:
        raise ValueError("Developer cannot create users")

    if (
        current_user.role == UserRole.MANAGER
        and user_data.role != UserRole.DEVELOPER
    ):
        raise ValueError("Manager can only create developers")

    if user_data.role == UserRole.ADMIN:
        raise ValueError("Admin cannot be created through this endpoint")

    existing_user = repository.get_user_by_email(
        db,
        user_data.email
    )

    if existing_user:
        raise ValueError("Email already registered")

    password_hash = hash_password(user_data.password)

    user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=password_hash,
        role=user_data.role,
    )

    return repository.create_user(db, user)