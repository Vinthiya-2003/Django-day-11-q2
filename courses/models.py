from django.db import models
from django.conf import settings

# Import via string to avoid circular import: 'accounts.StudentProfile'
class Course(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Optionally tie to instructor
    instructor = models.ForeignKey(
        'accounts.InstructorProfile',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='courses'
    )

    def __str__(self):
        return self.title

class StudentProgress(models.Model):
    student = models.ForeignKey(
        'accounts.StudentProfile',
        on_delete=models.CASCADE,           # <-- KEY: delete progress when student profile is deleted
        related_name='progress_entries'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,           # delete progress if course is deleted
        related_name='progress_entries'
    )
    percent_complete = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    last_accessed = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('student', 'course')  # one progress row per course per student

    def __str__(self):
        return f"{self.student.user.username} – {self.course.title} ({self.percent_complete}%)"
