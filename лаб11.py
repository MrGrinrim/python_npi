import os
import sys
import subprocess

def install_django():
    try:
        print("Установка Django...")
        result = subprocess.run([sys.executable, "-m", "pip", "install", "django"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("Django успешно установлен!")
            return True
        else:
            print("Ошибка при установке Django:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"Не удалось установить Django: {e}")
        return False

def create_django_project():
    if not install_django():
        return
    
    print("\nСоздание Django проекта для фитнес-приложения...")
    print("=" * 50)
    
    project_name = "fitness_project"
    
    try:
        if not os.path.exists(project_name):
            result = subprocess.run([sys.executable, "-m", "django", "startproject", project_name], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print(f"Проект {project_name} создан")
            else:
                print("Ошибка при создании проекта:")
                print(result.stderr)
                return
        else:
            print(f"Проект {project_name} уже существует")
        
        os.chdir(project_name)
        
        if not os.path.exists("workouts"):
            result = subprocess.run([sys.executable, "manage.py", "startapp", "workouts"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("Приложение workouts создано")
            else:
                print("Ошибка при создании приложения:")
                print(result.stderr)
                return
        
        create_project_files()
        
        print("\nИнструкция для запуска:")
        print("1. Перейдите в папку проекта:")
        print(f"   cd {project_name}")
        print("2. Примените миграции:")
        print("   python manage.py migrate")
        print("3. Создайте суперпользователя:")
        print("   python manage.py createsuperuser")
        print("4. Запустите сервер:")
        print("   python manage.py runserver")
        print("5. Откройте в браузере: http://127.0.0.1:8000/")
        
    except Exception as e:
        print(f"Ошибка: {e}")

def create_project_files():
    create_models()
    create_views()
    create_urls()
    create_templates()
    update_settings()

def create_models():
    models_code = '''from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class WorkoutType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return self.name

class DailyWorkout(models.Model):
    date = models.DateField(default=timezone.now)
    workout_type = models.ForeignKey(WorkoutType, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.IntegerField()
    difficulty = models.CharField(max_length=50, choices=[
        ('beginner', 'Начинающий'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый')
    ])
    
    def __str__(self):
        return f"{self.date} - {self.title}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    selected_workout_types = models.ManyToManyField(WorkoutType)
    
    def __str__(self):
        return self.user.username
'''
    with open("workouts/models.py", "w", encoding="utf-8") as f:
        f.write(models_code)

def create_views():
    views_code = '''from django.shortcuts import render, redirect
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
'''
    with open("workouts/views.py", "w", encoding="utf-8") as f:
        f.write(views_code)

def create_urls():
    urls_code = '''from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile_settings, name='profile'),
]
'''
    with open("workouts/urls.py", "w", encoding="utf-8") as f:
        f.write(urls_code)

def create_templates():
    os.makedirs("workouts/templates", exist_ok=True)
    
    base_html = '''<!DOCTYPE html>
<html>
<head>
    <title>Фитнес-приложение</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="/">Фитнес</a>
            <div class="navbar-nav">
                {% if user.is_authenticated %}
                    <a class="nav-link" href="/dashboard/">Главная</a>
                    <a class="nav-link" href="/profile/">Профиль</a>
                    <a class="nav-link" href="/admin/logout/">Выйти</a>
                {% else %}
                    <a class="nav-link" href="/admin/login/">Войти</a>
                {% endif %}
            </div>
        </div>
    </nav>
    <div class="container mt-4">
        {% block content %}
        {% endblock %}
    </div>
</body>
</html>
'''
    with open("workouts/templates/base.html", "w", encoding="utf-8") as f:
        f.write(base_html)
    
    dashboard_html = '''{% extends "base.html" %}
{% block content %}
<h2>Ежедневная тренировка</h2>
{% if today_workout %}
<div class="card">
    <div class="card-body">
        <h5 class="card-title">{{ today_workout.title }}</h5>
        <h6 class="card-subtitle mb-2 text-muted">
            {{ today_workout.workout_type.name }} - {{ today_workout.get_difficulty_display }}
        </h6>
        <p class="card-text">{{ today_workout.description }}</p>
        <p class="card-text"><strong>Длительность:</strong> {{ today_workout.duration }} минут</p>
    </div>
</div>
{% else %}
<div class="alert alert-info">
    На сегодня тренировок нет. Обратитесь к администратору.
</div>
{% endif %}
{% endblock %}
'''
    with open("workouts/templates/dashboard.html", "w", encoding="utf-8") as f:
        f.write(dashboard_html)
    
    profile_html = '''{% extends "base.html" %}
{% block content %}
<h2>Настройки профиля</h2>
<form method="post">
    {% csrf_token %}
    <h4>Выберите типы тренировок:</h4>
    {% for workout_type in workout_types %}
    <div class="form-check">
        <input class="form-check-input" type="checkbox" name="workout_types" 
               value="{{ workout_type.id }}" 
               {% if workout_type in profile.selected_workout_types.all %}checked{% endif %}>
        <label class="form-check-label">
            {{ workout_type.name }}
        </label>
    </div>
    {% endfor %}
    <button type="submit" class="btn btn-primary mt-3">Сохранить</button>
</form>
{% endblock %}
'''
    with open("workouts/templates/profile.html", "w", encoding="utf-8") as f:
        f.write(profile_html)

def update_settings():
    settings_path = "fitness_project/settings.py"
    
    with open(settings_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    content = content.replace(
        "INSTALLED_APPS = [",
        "INSTALLED_APPS = [\n    'workouts',"
    )
    
    content = content.replace(
        "LANGUAGE_CODE = 'en-us'",
        "LANGUAGE_CODE = 'ru'"
    )
    
    content = content.replace(
        "TIME_ZONE = 'UTC'",
        "TIME_ZONE = 'Europe/Moscow'"
    )
    
    with open(settings_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    main_urls_code = '''from django.contrib import admin
from django.urls import path, include
from workouts import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('', include('workouts.urls')),
]
'''
    with open("fitness_project/urls.py", "w", encoding="utf-8") as f:
        f.write(main_urls_code)

def main():
    print("Создание Django фитнес-приложения")
    print("=" * 40)
    
    create_django_project()

if __name__ == "__main__":
    main()