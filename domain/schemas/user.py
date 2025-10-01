import enum
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class RoleEnum(str, enum.Enum):
    teacher = "teacher"
    admin = "admin"

class UserBase(BaseModel):
    email: str
    name: str
    role: RoleEnum

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[str] = None
    name: Optional[str] = None
    role: Optional[RoleEnum] = None

class UserOut(UserBase):
    id: str
    createdAt: datetime

    class Config:
        from_attributes = True  # Cambiar de orm_mode = True para Pydantic V2