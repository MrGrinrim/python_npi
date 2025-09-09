from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import DailyWorkout, WorkoutType, UserProfile

@login_required
def dashboard(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    today = timezone.now().date()
    today_workout = DailyWorkout.objects.filter(date=today).first()
    
    context = {
        'today_workout': today_workout,
        'profile': profile
    }
    return render(request, 'dashboard.html', context)

@login_required
def profile_settings(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        selected_types = request.POST.getlist('workout_types')
        profile.selected_workout_types.set(selected_types)
        profile.save()
        return redirect('dashboard')
    
    workout_types = WorkoutType.objects.all()
    context = {
        'workout_types': workout_types,
        'profile': profile
    }
    return render(request, 'profile.html', context)

def home(request):
    return render(request, 'home.html')
