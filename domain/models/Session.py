from datetime import datetime 
from typing import List, Optional, Literal, Union

class Session:
    def __init__(
        self,
        id: str,
        weekId: str,
        name: str,
        order: int,
        duration: int,  # minutos
        description: Optional[str] = None,
        # puede venir como string ISO (del front) o como datetime ya parseado
        date: Optional[Union[datetime, str]] = None,
    ):
        self.id = id
        self.weekId = weekId
        self.name = name
        self.order = order
        self.duration = duration
        self.description = description
        self.date = date