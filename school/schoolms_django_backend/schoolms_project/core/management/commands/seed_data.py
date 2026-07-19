from django.core.management.base import BaseCommand
from core.models import ClassRoom, Teacher, Student, AttendanceRecord, Notice


class Command(BaseCommand):
    help = "Seeds the database with sample data matching the original dashboard mock-up."

    def handle(self, *args, **options):
        teacher, _ = Teacher.objects.get_or_create(
            name="R. Kalaiselvi", defaults={"subject": "Mathematics"}
        )
        classroom, _ = ClassRoom.objects.get_or_create(
            name="12-A", defaults={"class_teacher": teacher}
        )

        # Pad out class/teacher counts so the summary cards resemble the mock-up.
        for i in range(2, 29):
            ClassRoom.objects.get_or_create(name=f"{(i % 12) + 1}-{'ABCD'[i % 4]}")
        for i in range(2, 83):
            Teacher.objects.get_or_create(name=f"Teacher {i}")

        students = [
            ("101", "A.Arikaran", 95),
            ("102", "M.Dhavamani", 91),
            ("103", "V.Krishnakumar", 89),
            ("104", "A.Mohamed tariq", 97),
            ("105", "M.Vishal", 97),
        ]

        for sid, name, attendance in students:
            student, _ = Student.objects.get_or_create(
                student_id=sid, defaults={"name": name, "classroom": classroom}
            )
            student.attendance_percentage = attendance
            student.save(update_fields=["attendance_percentage"])

        # Pad remaining students so the "Total Students" card can reach 1250 if desired.
        for i in range(106, 1251):
            Student.objects.get_or_create(
                student_id=str(i),
                defaults={"name": f"Student {i}", "classroom": classroom, "attendance_percentage": 92},
            )

        notices = [
            ("📢", "Parent Meeting on Friday."),
            ("📝", "Mid-Term Exams begin from 15th August."),
            ("🏆", "Annual Sports Day Registration Open."),
            ("🎉", "Independence Day Celebration Practice."),
        ]
        for icon, message in notices:
            Notice.objects.get_or_create(icon=icon, message=message)

        self.stdout.write(self.style.SUCCESS("Sample data seeded successfully."))
