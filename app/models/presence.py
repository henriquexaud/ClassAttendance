from __future__ import annotations

from datetime import datetime
from typing import Dict, Any


class Presence:
    def __init__(self, student_id: str, status: str, noted_at: datetime) -> None:
        self.student_id = student_id
        self.status = status
        self.noted_at = noted_at

    def to_dict(self) -> Dict[str, Any]:
        return {
            "student_id": self.student_id,
            "status": self.status,
            "noted_at": self.noted_at.isoformat(),
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Presence":
        return Presence(
            student_id=data["student_id"],
            status=data["status"],
            noted_at=datetime.fromisoformat(data["noted_at"]),
        )
