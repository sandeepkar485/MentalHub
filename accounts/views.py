from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from .forms import SignUpForm, StudentProfileForm
from django.contrib.auth.decorators import login_required

# ===========================
# Custom Login View
# ===========================
class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'


# ===========================
# Custom Logout View (Django 5 Safe)
# ===========================
def custom_logout(request):
    logout(request)  # log the user out
    return redirect('accounts:login')  # redirect to login page
    # If you want to show a custom logout page instead:
    # return render(request, 'accounts/logout.html')


# ===========================
# Signup View
# ===========================
def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        prof_form = StudentProfileForm(request.POST)
        if form.is_valid() and prof_form.is_valid():
            user = form.save()
            prof = prof_form.save(commit=False)
            prof.user = user
            prof.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
        prof_form = StudentProfileForm()
    return render(request, 'accounts/signup.html', {'form': form, 'prof_form': prof_form})


# ===========================
# Profile View
# ===========================
@login_required
def profile(request):
    user = request.user
    prof = getattr(user, 'studentprofile', None)
    
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=prof)
        if form.is_valid():
            form.save()
            return redirect('accounts:profile')
    else:
        form = StudentProfileForm(instance=prof)
    
    return render(request, 'accounts/profile.html', {'form': form})
