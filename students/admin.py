from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "name", "gender", "email", "phone", "enrollment_date", "is_active")
    search_fields = ("student_id", "name", "email")
    list_filter = ("gender", "is_active", "enrollment_date")
    ordering = ("student_id",)
