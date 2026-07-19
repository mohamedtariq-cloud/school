from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class ClassRoom(models.Model):
    """A class/section, e.g. '12-A'."""

    name = models.CharField(max_length=20, unique=True, help_text="e.g. 12-A")
    class_teacher = models.ForeignKey(
        "Teacher",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="classes_led",
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def student_count(self):
        return self.students.count()

    @property
    def average_attendance(self):
        agg = self.students.aggregate(avg=models.Avg("attendance_percentage"))
        return round(agg["avg"] or 0, 1)


class Teacher(models.Model):
    name = models.CharField(max_length=150)
    subject = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    joined_on = models.DateField(default=timezone.now)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True, help_text="School roll number, e.g. 101")
    name = models.CharField(max_length=150)
    classroom = models.ForeignKey(ClassRoom, on_delete=models.SET_NULL, null=True, related_name="students")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    admission_date = models.DateField(default=timezone.now)
    # Cached figure shown on the dashboard/table; recalculated from AttendanceRecord
    # whenever attendance is marked (see AttendanceRecord.save()).
    attendance_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=1,
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        ordering = ["student_id"]

    def __str__(self):
        return f"{self.student_id} - {self.name}"

    def recalculate_attendance(self):
        records = self.attendance_records.all()
        total = records.count()
        if total == 0:
            return
        present = records.filter(present=True).count()
        self.attendance_percentage = round((present / total) * 100, 1)
        self.save(update_fields=["attendance_percentage"])


class AttendanceRecord(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance_records")
    date = models.DateField(default=timezone.now)
    present = models.BooleanField(default=True)

    class Meta:
        unique_together = ("student", "date")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.student.student_id} - {self.date} - {'Present' if self.present else 'Absent'}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.student.recalculate_attendance()


class Notice(models.Model):
    ICON_CHOICES = [
        ("📢", "Announcement"),
        ("📝", "Exam"),
        ("🏆", "Sports"),
        ("🎉", "Event"),
    ]
    icon = models.CharField(max_length=4, choices=ICON_CHOICES, default="📢")
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.icon} {self.message}"
