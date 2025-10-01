from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class UnitBase(BaseModel):
    courseId: str
    name: str
    description: Optional[str] = None
    order: int

class UnitCreate(UnitBase):
    pass  # Hereda todos los campos de UnitBase, el ID se genera automáticamente

class UnitUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    order: Optional[int] = None

class UnitOut(UnitBase):
    id: str
    createdAt: datetime

    class Config:
        from_attributes = True  # Cambiar de orm_mode = True para Pydantic V2