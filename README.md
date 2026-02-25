# School Attendance System

A simple Python console app that demonstrates basic OOP for tracking student attendance using a JSON file for storage.

## What it does

- Create students and classrooms.
- Enroll students into classrooms.
- Schedule lessons for a classroom.
- Start an attendance session for a lesson.
- Mark presence for each student as `P` or `F`.
- View an attendance summary for a lesson.

## Project structure

- `app/models/` — plain Python classes (`Student`, `Classroom`, `Lesson`, `Attendance`, `Presence`).
- `app/storage/` — storage interface and JSON implementation.
- `app/services/` — `SchoolSystem` service that wires everything together.
- `app/main.py` — interactive CLI.

## How to run

```bash
python3 -m app.main
```

## CLI flow

1. Create a student (save the printed student ID).
2. Create a classroom (save the classroom ID).
3. Enroll the student in the classroom (use both IDs).
4. Schedule a lesson (classroom ID, topic, date `YYYY-MM-DD`); save the lesson ID.
5. Start attendance (use the lesson ID); save the attendance ID.
6. Mark presence (attendance ID, student ID, status `P` for present, `F` for absent).
7. List attendance summary (attendance ID) to see each student's status and timestamp.

## Data storage

Data is persisted to `app/data/school_data.json`. Delete that file if you want to start fresh.
