from datetime import datetime
from typing import List, Optional, TYPE_CHECKING
from pydantic import BaseModel

if TYPE_CHECKING:
    from .student import StudentOut

class CourseBase(BaseModel):
    name: str
    description: Optional[str] = None
    teacherId: str
    schedule: str
    room: str

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    teacherId: Optional[str] = None
    schedule: Optional[str] = None
    room: Optional[str] = None

class CourseOut(CourseBase):
    id: int
    createdAt: datetime

    class Config:
        from_attributes = True

class CourseWithStudents(CourseOut):
    students: List["StudentOut"] = []

    class Config:
        from_attributes = True