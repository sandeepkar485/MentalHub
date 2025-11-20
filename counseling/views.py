# counseling/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Resource, Appointment, MoodEntry
from .forms import AppointmentForm, MoodEntryForm
from django.utils import timezone

from django.shortcuts import render, get_object_or_404
from .models import Resource

def resources_detail(request, id):
    resource = get_object_or_404(Resource, id=id)
    return render(request, 'counseling/resources_detail.html', {'resource': resource})

def resources_list(request):
    q = request.GET.get('q','')
    resources = Resource.objects.order_by('-created_at')
    if q:
        resources = resources.filter(title__icontains=q)
    return render(request, 'counseling/resources_list.html', {'resources': resources, 'q': q})

@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.student = request.user
            appt.save()
            return redirect('counseling:my_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'counseling/appointment_book.html', {'form': form})

@login_required
def my_appointments(request):
    appts = Appointment.objects.filter(student=request.user).order_by('-scheduled_at')
    return render(request, 'counseling/appointments_list.html', {'appts': appts})

@login_required
def mood_tracker(request):
    if request.method == 'POST':
        form = MoodEntryForm(request.POST)
        if form.is_valid():
            me = form.save(commit=False)
            me.student = request.user
            me.save()
            return redirect('counseling:mood_tracker')
    else:
        form = MoodEntryForm()
    entries = MoodEntry.objects.filter(student=request.user).order_by('-date')[:20]
    return render(request, 'counseling/mood_tracking.html', {'form': form, 'entries': entries})
