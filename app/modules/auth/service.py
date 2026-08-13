from sqlalchemy.orm import Session

from app.core.security import verify_password, create_access_token
from app.modules.users import repository


def login_user(db: Session, email: str, password: str):
    user = repository.get_user_by_email(db, email)

    if not user:
        raise ValueError("Invalid email or password")

    if not verify_password(password, user.password_hash):
        raise ValueError("Invalid email or password")

    access_token = create_access_token(
        {
            "sub": str(user.id),
            "role": user.role.value,
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }