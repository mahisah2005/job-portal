from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    # Using the real logged-in user data
    context = {
        'user': request.user
    }
    return render(request, 'dashboard/home.html', context)

@login_required
def history(request):
    from jobs.models import JobApplication
    from quiz.models import QuizResult
    from notifications.models import Notification
    
    applications = JobApplication.objects.filter(user=request.user).order_by('-applied_on')
    quizzes = QuizResult.objects.filter(user=request.user).order_by('-date')
    history_notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'applications': applications,
        'quizzes': quizzes,
        'notifications': history_notifications
    }
    return render(request, 'dashboard/history.html', context)
