from datetime import datetime, date
from typing import List, Optional, Literal, Union
from models import Student

class Course:
    def __init__(
        self,
        id: str,
        name: str,
        description: Optional[str],
        teacherId: str,
        students: Optional[List[Student]],
        schedule: str,
        room: str,
        createdAt: datetime,
    ):
        self.id = id
        self.name = name
        self.description = description
        self.teacherId = teacherId
        # evita lista mutable por defecto
        self.students = students if students is not None else []
        self.schedule = schedule
        self.room = room
        self.createdAt = createdAt