# accounts/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import StudentProfile

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=False)
    last_name = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ("username","email","first_name","last_name","password1","password2")

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ["student_id","course","year","phone","consent_given"]
