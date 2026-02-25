from __future__ import annotations

from datetime import date
from typing import Dict, Any


class Lesson:
    def __init__(self, lesson_id: str, classroom_id: str, topic: str, scheduled_for: date) -> None:
        self.lesson_id = lesson_id
        self.classroom_id = classroom_id
        self.topic = topic
        self.scheduled_for = scheduled_for

    def to_dict(self) -> Dict[str, Any]:
        return {
            "lesson_id": self.lesson_id,
            "classroom_id": self.classroom_id,
            "topic": self.topic,
            "scheduled_for": self.scheduled_for.isoformat(),
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Lesson":
        return Lesson(
            lesson_id=data["lesson_id"],
            classroom_id=data["classroom_id"],
            topic=data["topic"],
            scheduled_for=date.fromisoformat(data["scheduled_for"]),
        )
