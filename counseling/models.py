# counseling/models.py
from django.db import models
from django.contrib.auth.models import User

class Resource(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    url = models.URLField(blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending','Pending'),
        ('confirmed','Confirmed'),
        ('cancelled','Cancelled'),
        ('completed','Completed'),
    ]
    student = models.ForeignKey(User, related_name='appointments', on_delete=models.CASCADE)
    counselor = models.ForeignKey(User, related_name='counselor_appointments', on_delete=models.SET_NULL, null=True, blank=True)
    scheduled_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student.username} @ {self.scheduled_at} ({self.status})"

class MoodEntry(models.Model):
    student = models.ForeignKey(User, related_name='mood_entries', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    rating = models.IntegerField()  # 1-10
    note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student.username} - {self.date} - {self.rating}"
