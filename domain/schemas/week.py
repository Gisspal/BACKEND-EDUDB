from datetime import date
from typing import Optional
from pydantic import BaseModel

class WeekBase(BaseModel):
    unitId: str
    name: str
    order: int
    startDate: date
    endDate: date
    description: Optional[str] = None

class WeekCreate(WeekBase):
    pass  # Hereda todos los campos de WeekBase, el ID se genera automáticamente

class WeekUpdate(BaseModel):
    name: Optional[str] = None
    order: Optional[int] = None
    startDate: Optional[date] = None
    endDate: Optional[date] = None
    description: Optional[str] = None

class WeekOut(WeekBase):
    id: str

    class Config:
        from_attributes = True  # Cambiar de orm_mode = True para Pydantic V2