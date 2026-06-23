from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Habit, Goal, Challenge

def home(request):
    """Главная страница с дашбордом"""
    if request.user.is_authenticated:
        habits = Habit.objects.filter(user=request.user)[:5]
        goals = Goal.objects.filter(user=request.user, status='active')
        challenges = Challenge.objects.filter(is_active=True)[:4]
        return render(request, 'main/dashboard.html', {
            'habits': habits,
            'goals': goals,
            'challenges': challenges,
        })
    return render(request, 'main/landing.html')

@login_required
def habits(request):
    """Страница привычек"""
    if request.method == 'POST':
        name = request.POST.get('name')
        icon = request.POST.get('icon', '🔥')
        if name:
            Habit.objects.create(user=request.user, name=name, icon=icon)
        return redirect('habits')
    
    habits_list = Habit.objects.filter(user=request.user)
    return render(request, 'main/habits.html', {'habits': habits_list})

@login_required
def toggle_habit(request, id):
    """Отметить привычку выполненной"""
    habit = get_object_or_404(Habit, id=id, user=request.user)
    habit.completed_today = not habit.completed_today
    if habit.completed_today:
        habit.streak += 1
        habit.total_completed += 1
    else:
        habit.streak = 0
    habit.save()
    return redirect('habits')

@login_required
def goals(request):
    """Страница целей"""
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        deadline = request.POST.get('deadline')
        if title and deadline:
            Goal.objects.create(
                user=request.user,
                title=title,
                description=description,
                deadline=deadline
            )
        return redirect('goals')
    
    goals_list = Goal.objects.filter(user=request.user)
    return render(request, 'main/goals.html', {'goals': goals_list})

@login_required
def challenges(request):
    """Страница челленджей"""
    challenges_list = Challenge.objects.filter(is_active=True)
    return render(request, 'main/challenges.html', {'challenges': challenges_list})

@login_required
def profile(request):
    """Личный кабинет с аналитикой"""
    habits_count = Habit.objects.filter(user=request.user).count()
    completed_habits = Habit.objects.filter(user=request.user, completed_today=True).count()
    goals_count = Goal.objects.filter(user=request.user).count()
    completed_goals = Goal.objects.filter(user=request.user, status='completed').count()
    
    return render(request, 'main/profile.html', {
        'habits_count': habits_count,
        'completed_habits': completed_habits,
        'goals_count': goals_count,
        'completed_goals': completed_goals,
    })



