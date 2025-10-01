from sqlalchemy import Column, String, Text, Integer, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from infrastructure.db.context import Base

class UnitDB(Base):
    __tablename__ = "units"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)  # Cambiar a Integer
    courseId = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)  # Cambiar a Integer
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    order = Column(Integer, nullable=False, default=1)
    createdAt = Column(DateTime, nullable=False, server_default=func.now())

    course = relationship("CourseDB", back_populates="units")
    weeks = relationship("WeekDB", back_populates="unit", cascade="all, delete-orphan")