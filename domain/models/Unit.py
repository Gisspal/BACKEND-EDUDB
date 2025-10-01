from datetime import datetime, date
from typing import List, Optional, Literal, Union

class Unit:
    def __init__(
        self,
        id: str,
        courseId: str,
        name: str,
        description: Optional[str],
        order: int,
        createdAt: datetime,
    ):
        self.id = id
        self.courseId = courseId
        self.name = name
        self.description = description
        self.order = order
        self.createdAt = createdAt