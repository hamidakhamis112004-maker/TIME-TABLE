from django.db import models
from django.utils import timezone

class User(models.Model):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('student', 'Student'),
    )
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return self.username


class Timetable(models.Model):
    name = models.CharField(max_length=200)
    file_path = models.FileField(upload_to='uploads/')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='timetables')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class ChatMessage(models.Model):
    statement = models.TextField()
    send_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="messages")
    send_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.send_by.username}: {self.statement[:30]}"
