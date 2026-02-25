from __future__ import annotations

import uuid
from datetime import date, datetime
from typing import Any, Dict, List

from app.models.student import Student
from app.models.classroom import Classroom
from app.models.lesson import Lesson
from app.models.attendance import Attendance
from app.models.presence import Presence
from app.storage.base import Storage


ALLOWED_STATUSES = {"P", "F"}  # P = Present, F = Absent


class SchoolSystem:
    def __init__(self, storage: Storage) -> None:
        self.storage = storage
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        raw = self.storage.load()
        return {
            "students": {k: Student.from_dict(v) for k, v in raw.get("students", {}).items()},
            "classrooms": {k: Classroom.from_dict(v) for k, v in raw.get("classrooms", {}).items()},
            "lessons": {k: Lesson.from_dict(v) for k, v in raw.get("lessons", {}).items()},
            "attendances": {k: Attendance.from_dict(v) for k, v in raw.get("attendances", {}).items()},
        }

    def _save(self) -> None:
        serialized = {
            "students": {k: v.to_dict() for k, v in self.data["students"].items()},
            "classrooms": {k: v.to_dict() for k, v in self.data["classrooms"].items()},
            "lessons": {k: v.to_dict() for k, v in self.data["lessons"].items()},
            "attendances": {k: v.to_dict() for k, v in self.data["attendances"].items()},
        }
        self.storage.save(serialized)

    def create_student(self, name: str, email: str | None = None) -> Student:
        student_id = str(uuid.uuid4())
        student = Student(student_id, name, email)
        self.data["students"][student_id] = student
        self._save()
        return student

    def create_classroom(self, name: str) -> Classroom:
        classroom_id = str(uuid.uuid4())
        classroom = Classroom(classroom_id, name)
        self.data["classrooms"][classroom_id] = classroom
        self._save()
        return classroom

    def enroll_student(self, classroom_id: str, student_id: str) -> None:
        classroom = self.data["classrooms"].get(classroom_id)
        if classroom is None:
            raise ValueError("Classroom not found")
        if student_id not in self.data["students"]:
            raise ValueError("Student not found")
        classroom.add_student(student_id)
        self._save()

    def schedule_lesson(self, classroom_id: str, topic: str, scheduled_for: date) -> Lesson:
        if classroom_id not in self.data["classrooms"]:
            raise ValueError("Classroom not found")
        lesson_id = str(uuid.uuid4())
        lesson = Lesson(lesson_id, classroom_id, topic, scheduled_for)
        self.data["lessons"][lesson_id] = lesson
        self._save()
        return lesson

    def start_attendance(self, lesson_id: str) -> Attendance:
        if lesson_id not in self.data["lessons"]:
            raise ValueError("Lesson not found")
        attendance_id = str(uuid.uuid4())
        attendance = Attendance(attendance_id, lesson_id)
        self.data["attendances"][attendance_id] = attendance
        self._save()
        return attendance

    def mark_presence(self, attendance_id: str, student_id: str, status: str) -> Presence:
        normalized = status.upper()
        if normalized not in ALLOWED_STATUSES:
            raise ValueError("Status must be 'P' or 'F'")

        attendance = self.data["attendances"].get(attendance_id)
        if attendance is None:
            raise ValueError("Attendance not found")

        lesson = self.data["lessons"].get(attendance.lesson_id)
        if lesson is None:
            raise ValueError("Lesson not found")

        classroom = self.data["classrooms"].get(lesson.classroom_id)
        if classroom is None:
            raise ValueError("Classroom not found")

        if student_id not in classroom.student_ids:
            raise ValueError("Student is not enrolled in this classroom")

        presence = Presence(student_id, normalized, datetime.utcnow())
        attendance.upsert_presence(presence)
        self._save()
        return presence

    def list_students(self) -> List[Student]:
        return list(self.data["students"].values())

    def list_classrooms(self) -> List[Classroom]:
        return list(self.data["classrooms"].values())

    def list_lessons(self, classroom_id: str | None = None) -> List[Lesson]:
        lessons = list(self.data["lessons"].values())
        if classroom_id:
            return [lesson for lesson in lessons if lesson.classroom_id == classroom_id]
        return lessons

    def list_attendances(self, lesson_id: str | None = None) -> List[Attendance]:
        attendances = list(self.data["attendances"].values())
        if lesson_id:
            return [att for att in attendances if att.lesson_id == lesson_id]
        return attendances

    def get_attendance_summary(self, attendance_id: str) -> Dict[str, Any]:
        attendance = self.data["attendances"].get(attendance_id)
        if attendance is None:
            raise ValueError("Attendance not found")

        students = self.data["students"]
        return {
            "attendance_id": attendance.attendance_id,
            "lesson_id": attendance.lesson_id,
            "created_at": attendance.created_at,
            "records": [
                {
                    "student": students[p.student_id].name,
                    "status": p.status,
                    "noted_at": p.noted_at,
                }
                for p in attendance.presences
            ],
        }
