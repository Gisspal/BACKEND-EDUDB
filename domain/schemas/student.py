from datetime import date
from typing import Optional
from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    email: str
    enrollmentDate: date

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    enrollmentDate: Optional[date] = None

class StudentOut(StudentBase):
    id: int  # Si eliges Opción 1, o mantén str si eliges Opción 2

    class Config:
        from_attributes = True