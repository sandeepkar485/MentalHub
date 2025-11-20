# counseling/forms.py
from django import forms
from .models import Appointment, MoodEntry

class AppointmentForm(forms.ModelForm):
    scheduled_at = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type':'datetime-local'}))
    class Meta:
        model = Appointment
        fields = ['scheduled_at', 'duration_minutes', 'notes']

class MoodEntryForm(forms.ModelForm):
    class Meta:
        model = MoodEntry
        fields = ['rating', 'note']
