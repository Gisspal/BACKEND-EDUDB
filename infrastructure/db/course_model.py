from sqlalchemy import (
    Column, Integer, String, Text, DateTime, ForeignKey, Table, UniqueConstraint, Index
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from infrastructure.db.context import Base

# Tabla pivote many-to-many Course <-> Student
course_students = Table(
    "course_students",
    Base.metadata,
    Column("course_id", Integer, ForeignKey("courses.id", ondelete="CASCADE"), primary_key=True),
    Column("student_id", Integer, ForeignKey("students.id", ondelete="CASCADE"), primary_key=True),
    UniqueConstraint("course_id", "student_id", name="uq_course_student"),
)

class CourseDB(Base):
    __tablename__ = "courses"
    __table_args__ = (Index("ix_courses_name", "name"),)

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    teacherId = Column(String, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    schedule = Column(String, nullable=False)
    room = Column(String, nullable=False)
    createdAt = Column(DateTime, nullable=False, server_default=func.now())

    # Relaciones
    teacher = relationship("UserDB", back_populates="courses")
    students = relationship("StudentDB", secondary=course_students, back_populates="courses", lazy="joined")
    units = relationship("UnitDB", back_populates="course", cascade="all, delete-orphan")