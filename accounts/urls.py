from django.urls import path
from .views import CustomLoginView, signup, profile, custom_logout

app_name = 'accounts'

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name='login'),
    path('signup/', signup, name='signup'),
    path('profile/', profile, name='profile'),
    path('logout/', custom_logout, name='logout'),
]
