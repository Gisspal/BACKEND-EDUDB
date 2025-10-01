from datetime import datetime, date
from typing import List, Optional, Literal, Union


class Student:
    def __init__(self, id: str, name: str, email: str, enrollmentDate: date):
        self.id = id
        self.name = name
        self.email = email
        self.enrollmentDate = enrollmentDate