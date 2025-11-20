# accounts/admin.py
from django.contrib import admin
from .models import StudentProfile, CounselorProfile

admin.site.register(StudentProfile)
admin.site.register(CounselorProfile)
