from datetime import datetime
from typing import Literal

class User:
    def __init__(self, id: str, email: str, password: str, name: str, role: Literal["teacher", "admin"], createdAt: datetime):
        self.id = id
        self.email = email
        self.password = password
        self.name = name
        self.role = role
        self.createdAt = createdAt
