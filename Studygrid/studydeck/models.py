from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    total_uploads = models.PositiveIntegerField(default=0)
    total_views = models.PositiveIntegerField(default=0)

# models.py
class Note(models.Model):
    STUDENT_TYPE_CHOICES = [('school', 'School'), ('college', 'College')]
    NOTE_TYPE_CHOICES = [('qp', 'Question Paper'), ('notes', 'Notes')]
    # School-specific fields
    CLASS_CHOICES = [(str(i), f"Class {i}") for i in range(1, 13)]
    TERM_CHOICES = [('I', '1st Term'), ('II', '2nd Term'), ('III', '3rd Term')]
    EXAM_TYPE_CHOICES = [
        ('quarterly', 'Quarterly Exam'),
        ('halfyearly', 'Half-Yearly Exam'),
        ('annual', 'Annual Exam')
    ]
    MEDIUM_CHOICES = [('tamil', 'Tamil'), ('english', 'English')]

    student_type = models.CharField(max_length=10, choices=STUDENT_TYPE_CHOICES,default='college')
    note_type = models.CharField(max_length=10, choices=NOTE_TYPE_CHOICES,default='notes')
    class_field = models.CharField(max_length=2, choices=CLASS_CHOICES, blank=True)
    term = models.CharField(max_length=4, choices=TERM_CHOICES, blank=True)
    exam_type = models.CharField(max_length=12, choices=EXAM_TYPE_CHOICES, blank=True)
    medium = models.CharField(max_length=7, choices=MEDIUM_CHOICES, blank=True)
    # Common fields
    subject = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='notes/')
    department = models.CharField(max_length=100, blank=True)
    semester = models.CharField(max_length=20, blank=True)
    year = models.CharField(max_length=10, blank=True)
    tags = models.CharField(max_length=200, blank=True)
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='notes')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    view_count = models.PositiveIntegerField(default=0)

def __str__(self):
        return self.title

class Comment(models.Model):
    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Report(models.Model):
    note = models.ForeignKey(Note, on_delete=models.CASCADE)
    reporter = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

