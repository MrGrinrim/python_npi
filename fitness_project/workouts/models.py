from django.db import models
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
