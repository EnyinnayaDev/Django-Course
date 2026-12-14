from django.db import models
from django.conf import settings

# Create your models here.
class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    level = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_students')
    courses = models.ManyToManyField(
        'Course',
        through='CourseRegistered',
        related_name='students'
    )
    
class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title
    
class CourseRegistered(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='course_registrations'
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='student_registrations'
    )

    date_enrolled = models.DateField(auto_now_add=True)
    grade = models.CharField(max_length=5, blank=True)
    status = models.CharField(max_length=20, default='active')

    def __str__(self):
        return f'{self.student} - {self.course}'