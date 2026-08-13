from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)
    manager_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    members = relationship(
        "User",
        secondary="project_members",
        back_populates="projects"
    )