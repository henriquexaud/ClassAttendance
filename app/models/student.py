from __future__ import annotations

from typing import Dict, Any


class Student:
    def __init__(self, student_id: str, name: str, email: str | None = None) -> None:
        self.student_id = student_id
        self.name = name
        self.email = email

    def to_dict(self) -> Dict[str, Any]:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Student":
        return Student(
            student_id=data["student_id"],
            name=data["name"],
            email=data.get("email"),
        )
