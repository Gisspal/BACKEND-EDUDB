from datetime import date, datetime
from typing import Literal, Optional

class Week:
    def __init__(
        self,
        id: str,
        unitId: str,
        name: str,
        order: int,
        startDate: date,
        endDate: date,
        description: Optional[str] = None,
    ):
        self.id = id
        self.unitId = unitId
        self.name = name
        self.order = order
        self.startDate = startDate
        self.endDate = endDate
        self.description = description