from django.urls import path
from . import views

app_name = 'counseling'

urlpatterns = [
    path('resources/', views.resources_list, name='resources'),
    path('resource/<int:id>/', views.resources_detail, name='resources_detail'),  # <-- Updated name
    path('book/', views.book_appointment, name='book'),
    path('my/', views.my_appointments, name='my_appointments'),
    path('mood/', views.mood_tracker, name='mood_tracker'),
]
