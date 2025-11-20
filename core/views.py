# core/views.py
from django.shortcuts import render
from counseling.models import Resource

def home(request):
    # show latest resources on homepage
    resources = Resource.objects.order_by('-created_at')[:6]
    return render(request, 'core/home.html', {'resources': resources})

def about(request):
    return render(request, 'core/about.html')
