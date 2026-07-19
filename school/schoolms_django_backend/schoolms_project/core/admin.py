from django.contrib import admin
from .models import ClassRoom, Teacher, Student, AttendanceRecord, Notice


@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    list_display = ("name", "class_teacher", "student_count", "average_attendance")
    search_fields = ("name",)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("name", "subject", "email", "phone", "joined_on")
    search_fields = ("name", "subject")
    list_filter = ("subject",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "name", "classroom", "attendance_percentage")
    search_fields = ("student_id", "name")
    list_filter = ("classroom",)
    readonly_fields = ("attendance_percentage",)


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ("student", "date", "present")
    list_filter = ("date", "present", "student__classroom")
    date_hierarchy = "date"


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ("icon", "message", "created_at", "is_active")
    list_filter = ("is_active", "icon")
