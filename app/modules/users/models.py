from sqlalchemy import Column, Integer, String, Boolean, Enum
from sqlalchemy.orm import relationship

from app.core.database import Base
from app.modules.users.enums import UserRole


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)

    role = Column(
        Enum(
            UserRole,
            name="user_role",
            values_callable=lambda enum: [item.value for item in enum]
        ),
        nullable=False
    )

    is_active = Column(Boolean, default=True)

    projects = relationship(
        "Project",
        secondary="project_members",
        back_populates="members"
    )