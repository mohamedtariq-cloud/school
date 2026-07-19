# SchoolMS — Django Backend

A Django backend for the "Ponnaiya Ramajayam Public School" dashboard. It
replaces the hardcoded numbers in the original `static.html` with real data
from a database: students, teachers, classes, attendance and notices, all
manageable from Django's built-in admin panel.

## What's included

- **`core` app** with models: `ClassRoom`, `Teacher`, `Student`,
  `AttendanceRecord`, `Notice`.
- **Dashboard view** (`/`) — renders the same look and feel as the original
  page, but every number (total students, teachers, classes, attendance %,
  student table, notices) is pulled live from the database.
- **Django admin** (`/admin/`) — add/edit students, teachers, classes, mark
  daily attendance, post notices. No custom CRUD UI needed to get started.
- **Read-only JSON API** for a JS front end that wants to refresh data
  without a full page reload:
  - `GET /api/stats/` — total students/teachers/classes/attendance
  - `GET /api/students/` — student list (optional `?class=12-A` filter)
  - `GET /api/notices/` — active notices
- **`seed_data` management command** — populates sample data matching the
  original mock-up (same 5 students, same notices).
- Attendance is tracked per day via `AttendanceRecord`; each student's
  displayed `attendance_percentage` is recalculated automatically whenever
  a record is saved.

## Setup

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create an admin user
python manage.py createsuperuser

# 5. (optional) Load sample data matching the original mock-up
python manage.py seed_data

# 6. Run the dev server
python manage.py runserver
```

Then visit:
- `http://127.0.0.1:8000/` — the dashboard
- `http://127.0.0.1:8000/admin/` — manage students, teachers, classes, attendance, notices

## Project layout

```
schoolms_project/
├── manage.py
├── requirements.txt
├── schoolms/              # project settings, root urls
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── core/                  # the app: models, admin, views
    ├── models.py
    ├── admin.py
    ├── views.py
    ├── urls.py
    ├── management/commands/seed_data.py
    └── templates/core/dashboard.html
```

## Notes on the data model

- `Student.attendance_percentage` is a cached field shown in the table and
  cards. It's automatically recalculated from `AttendanceRecord` rows
  whenever attendance is marked (present/absent per day), so you get both a
  fast dashboard read and an auditable daily history.
- `ClassRoom` has convenience properties `student_count` and
  `average_attendance`, handy for a future "Classes" page.
- Everything is registered in `admin.py`, so you can start managing data
  immediately without building any forms.

## Next steps you may want

- Add authentication-gated dashboards per role (admin/teacher/parent).
- Add exam/fees models if you want the "Exams and Fees" mentioned in the
  hero text to become real features (not in this build — only Students,
  Teachers, Classes, Attendance were in the mock-up's data).
- Swap SQLite for Postgres in `settings.py` for production.
- Add Django REST Framework if you want a fuller API (auth, pagination,
  write endpoints) beyond the three read-only JSON endpoints included here.
