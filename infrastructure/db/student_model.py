from sqlalchemy import Column, Integer, String, Date, UniqueConstraint
from sqlalchemy.orm import relationship
from infrastructure.db.context import Base

class StudentDB(Base):
    __tablename__ = "students"
    __table_args__ = (UniqueConstraint("email", name="uq_students_email"),)

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, index=True)
    enrollmentDate = Column(Date, nullable=False)

    # relación M2M con Course
    courses = relationship("CourseDB", secondary="course_students", back_populates="students")
    
    def __repr__(self):
        return f"<StudentDB(id={self.id}, name='{self.name}', email='{self.email}')>"