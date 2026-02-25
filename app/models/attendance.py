from __future__ import annotations

from datetime import datetime
from typing import Dict, Any, List

from .presence import Presence


class Attendance:
    def __init__(self, attendance_id: str, lesson_id: str, created_at: datetime | None = None, presences: List[Presence] | None = None) -> None:
        self.attendance_id = attendance_id
        self.lesson_id = lesson_id
        self.created_at = created_at or datetime.utcnow()
        self.presences = presences or []

    def upsert_presence(self, presence: Presence) -> None:
        for index, current in enumerate(self.presences):
            if current.student_id == presence.student_id:
                self.presences[index] = presence
                return
        self.presences.append(presence)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "attendance_id": self.attendance_id,
            "lesson_id": self.lesson_id,
            "created_at": self.created_at.isoformat(),
            "presences": [p.to_dict() for p in self.presences],
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Attendance":
        return Attendance(
            attendance_id=data["attendance_id"],
            lesson_id=data["lesson_id"],
            created_at=datetime.fromisoformat(data["created_at"]),
            presences=[Presence.from_dict(item) for item in data.get("presences", [])],
        )
