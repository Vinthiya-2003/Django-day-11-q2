from django.contrib import admin
from .models import Course, StudentProgress

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ('title', 'instructor', 'created_at')

@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'percent_complete', 'last_accessed')
    list_filter = ('course',)
