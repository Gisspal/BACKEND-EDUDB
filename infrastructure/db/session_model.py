from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from infrastructure.db.context import Base

class SessionDB(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)  # Cambiar a Integer
    weekId = Column(Integer, ForeignKey("weeks.id", ondelete="CASCADE"), nullable=False)  # Cambiar a Integer
    name = Column(String, nullable=False)
    order = Column(Integer, nullable=False, default=1)
    duration = Column(Integer, nullable=False)  # minutos
    description = Column(Text, nullable=True)
    date = Column(DateTime, nullable=True)

    week = relationship("WeekDB", back_populates="sessions")