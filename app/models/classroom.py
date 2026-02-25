from __future__ import annotations

from typing import Dict, Any, List


class Classroom:
    def __init__(self, classroom_id: str, name: str, student_ids: List[str] | None = None) -> None:
        self.classroom_id = classroom_id
        self.name = name
        self.student_ids = student_ids or []

    def add_student(self, student_id: str) -> None:
        if student_id not in self.student_ids:
            self.student_ids.append(student_id)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "classroom_id": self.classroom_id,
            "name": self.name,
            "student_ids": self.student_ids,
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Classroom":
        return Classroom(
            classroom_id=data["classroom_id"],
            name=data["name"],
            student_ids=list(data.get("student_ids", [])),
        )
