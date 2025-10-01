from datetime import datetime
from typing import Optional
from pydantic import BaseModel, validator

class SessionCreate(BaseModel):
    id: str
    weekId: str
    name: str
    order: int
    duration: int                   # minutos
    description: Optional[str] = None
    date: Optional[datetime] = None # puede venir string ISO o datetime

    @validator("date", pre=True)
    def parse_date(cls, v):
        if v is None:
            return v
        if isinstance(v, datetime):
            return v
        # soporta "2025-09-27T15:00:00Z" o sin Z
        try:
            return datetime.fromisoformat(str(v).replace("Z", "+00:00"))
        except Exception:
            return v

class SessionUpdate(BaseModel):
    name: Optional[str] = None
    order: Optional[int] = None
    duration: Optional[int] = None
    description: Optional[str] = None
    date: Optional[datetime] = None

class SessionOut(BaseModel):
    id: str
    weekId: str
    name: str
    order: int
    duration: int
    description: Optional[str] = None
    date: Optional[datetime] = None

    class Config:
        orm_mode = True
