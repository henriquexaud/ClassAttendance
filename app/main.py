from __future__ import annotations

from datetime import datetime
from pathlib import Path

from app.services.school_system import SchoolSystem
from app.storage.json_storage import JSONStorage


def prompt(msg: str) -> str:
    return input(msg).strip()


def seed_storage_path() -> Path:
    return Path(__file__).parent / "data" / "school_data.json"


def main() -> None:
    storage = JSONStorage(seed_storage_path())
    system = SchoolSystem(storage)

    actions = {
        "1": "Create student",
        "2": "Create classroom",
        "3": "Enroll student in classroom",
        "4": "Schedule lesson",
        "5": "Start attendance",
        "6": "Mark presence",
        "7": "List attendance summary",
        "0": "Quit",
    }

    while True:
        print("\n=== School Attendance System ===")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = prompt("Select option: ")

        try:
            if choice == "1":
                name = prompt("Student name: ")
                email = prompt("Student email (optional): ") or None
                student = system.create_student(name=name, email=email)
                print(f"Created student: {student.student_id} - {student.name}")

            elif choice == "2":
                name = prompt("Classroom name: ")
                classroom = system.create_classroom(name=name)
                print(f"Created classroom: {classroom.classroom_id} - {classroom.name}")

            elif choice == "3":
                classroom_id = prompt("Classroom ID: ")
                student_id = prompt("Student ID: ")
                system.enroll_student(classroom_id=classroom_id, student_id=student_id)
                print("Student enrolled.")

            elif choice == "4":
                classroom_id = prompt("Classroom ID: ")
                topic = prompt("Topic: ")
                date_str = prompt("Date (YYYY-MM-DD): ")
                scheduled_for = datetime.strptime(date_str, "%Y-%m-%d").date()
                lesson = system.schedule_lesson(classroom_id=classroom_id, topic=topic, scheduled_for=scheduled_for)
                print(f"Scheduled lesson: {lesson.lesson_id} on {lesson.scheduled_for}")

            elif choice == "5":
                lesson_id = prompt("Lesson ID: ")
                attendance = system.start_attendance(lesson_id=lesson_id)
                print(f"Started attendance: {attendance.attendance_id}")

            elif choice == "6":
                attendance_id = prompt("Attendance ID: ")
                student_id = prompt("Student ID: ")
                status = prompt("Status (P = present, F = absent): ")
                system.mark_presence(attendance_id=attendance_id, student_id=student_id, status=status)
                print("Presence recorded.")

            elif choice == "7":
                attendance_id = prompt("Attendance ID: ")
                summary = system.get_attendance_summary(attendance_id)
                print(f"Attendance {summary['attendance_id']} for lesson {summary['lesson_id']}")
                for record in summary["records"]:
                    print(f"- {record['student']}: {record['status']} at {record['noted_at']}")

            elif choice == "0":
                print("Bye!")
                break
            else:
                print("Invalid option.")
        except Exception as exc:  # keep CLI resilient
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
