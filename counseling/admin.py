# counseling/admin.py
from django.contrib import admin
from .models import Resource, Appointment, MoodEntry
admin.site.register(Resource)
admin.site.register(Appointment)
admin.site.register(MoodEntry)
