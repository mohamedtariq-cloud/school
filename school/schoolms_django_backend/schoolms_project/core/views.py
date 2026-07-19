from django.db.models import Avg
from django.http import JsonResponse
from django.shortcuts import render

from .models import ClassRoom, Teacher, Student, Notice


def dashboard(request):
    """Renders the school dashboard with live data pulled from the database."""
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_classes = ClassRoom.objects.count()
    avg_attendance = Student.objects.aggregate(avg=Avg("attendance_percentage"))["avg"] or 0

    context = {
        "total_students": total_students,
        "total_teachers": total_teachers,
        "total_classes": total_classes,
        "avg_attendance": round(avg_attendance, 1),
        "students": Student.objects.select_related("classroom").all()[:20],
        "notices": Notice.objects.filter(is_active=True)[:10],
    }
    return render(request, "core/dashboard.html", context)


# ---------------------------------------------------------------------
# Small read-only JSON API, in case a JS front end wants to fetch data
# without a full page reload (e.g. refreshing the stat cards).
# ---------------------------------------------------------------------

def api_stats(request):
    avg_attendance = Student.objects.aggregate(avg=Avg("attendance_percentage"))["avg"] or 0
    return JsonResponse(
        {
            "total_students": Student.objects.count(),
            "total_teachers": Teacher.objects.count(),
            "total_classes": ClassRoom.objects.count(),
            "avg_attendance": round(avg_attendance, 1),
        }
    )


def api_students(request):
    class_filter = request.GET.get("class")
    qs = Student.objects.select_related("classroom").all()
    if class_filter:
        qs = qs.filter(classroom__name=class_filter)

    data = [
        {
            "id": s.student_id,
            "name": s.name,
            "class": s.classroom.name if s.classroom else None,
            "attendance": float(s.attendance_percentage),
        }
        for s in qs
    ]
    return JsonResponse({"students": data})


def api_notices(request):
    data = [
        {"icon": n.icon, "message": n.message, "created_at": n.created_at.isoformat()}
        for n in Notice.objects.filter(is_active=True)
    ]
    return JsonResponse({"notices": data})
