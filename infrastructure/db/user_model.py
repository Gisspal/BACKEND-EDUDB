from sqlalchemy import Column, String, DateTime, Enum
from infrastructure.db.context import Base  # Cambiar esta línea
from domain.schemas.user import RoleEnum
from datetime import datetime

from sqlalchemy.orm import relationship
# … tu clase UserDB …
class UserDB(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    name = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), nullable=False)
    createdAt = Column(DateTime, nullable=False)
    # relación inversa
    courses = relationship("CourseDB", back_populates="teacher")