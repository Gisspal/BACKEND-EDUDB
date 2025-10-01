from sqlalchemy import Column, String, Integer, Date, Text, ForeignKey
from sqlalchemy.orm import relationship
from infrastructure.db.context import Base

class WeekDB(Base):
    __tablename__ = "weeks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)  # Agregar autoincrement=True
    unitId = Column(Integer, ForeignKey("units.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, nullable=False)
    order = Column(Integer, nullable=False, default=1)
    startDate = Column(Date, nullable=False)
    endDate = Column(Date, nullable=False)
    description = Column(Text, nullable=True)

    unit = relationship("UnitDB", back_populates="weeks")
    sessions = relationship("SessionDB", back_populates="week", cascade="all, delete-orphan")