from django.db import models
from django.contrib.auth.models import User

class Habit(models.Model):
    """Привычка пользователя"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="habits")
    name = models.CharField("Название привычки", max_length=100)
    description = models.TextField("Описание", blank=True)
    icon = models.CharField("Иконка", max_length=50, default="🔥")
    created_at = models.DateTimeField("Создана", auto_now_add=True)
    
    # Ведение привычки
    completed_today = models.BooleanField("Выполнена сегодня", default=False)
    streak = models.IntegerField("Дней подряд", default=0)
    total_completed = models.IntegerField("Всего выполнений", default=0)
    
    def __str__(self):
        return f"{self.icon} {self.name}"

class Goal(models.Model):
    """Цель пользователя"""
    STATUS_CHOICES = [
        ('active', 'В процессе'),
        ('completed', 'Достигнута'),
        ('failed', 'Провалена'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="goals")
    title = models.CharField("Название цели", max_length=200)
    description = models.TextField("Описание")
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default='active')
    deadline = models.DateField("Дедлайн")
    progress = models.IntegerField("Прогресс %", default=0)
    created_at = models.DateTimeField("Создана", auto_now_add=True)
    
    def __str__(self):
        return f"🎯 {self.title}"

class Challenge(models.Model):
    """Челлендж"""
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name="created_challenges")
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    prize = models.CharField("Награда", max_length=200, default="🏆 Слава и почет")
    participants = models.ManyToManyField(User, related_name="challenges")
    is_active = models.BooleanField("Активен", default=True)
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    
    def __str__(self):
        return f"⚔️ {self.title}"
