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
        "User",#Our User and Project are not directly connected for membership.They are connected through:project_members
        secondary="project_members"
    )