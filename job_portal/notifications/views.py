from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification, InterviewNotification

@login_required
def notification_list(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    interview_notifications = InterviewNotification.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'notifications': notifications,
        'interview_notifications': interview_notifications,
        'unread_count': notifications.filter(is_read=False).count()
    }
    return render(request, 'notifications/list.html', context)

@login_required
def mark_as_read(request, id):
    notif = get_object_or_404(Notification, id=id, user=request.user)
    notif.is_read = True
    notif.save()
    return redirect('notifications')

@login_required
def interviews(request):
    """Display all interview updates for the logged-in user"""
    # Use select_related to fetch job details in single query
    interview_notifications = InterviewNotification.objects.filter(user=request.user).select_related('job').order_by('-created_at')
    
    # Count by status
    selected_count = interview_notifications.filter(status='Selected').count()
    rejected_count = interview_notifications.filter(status='Rejected').count()
    pending_count = interview_notifications.filter(status='Pending').count()
    
    context = {
        'interview_notifications': interview_notifications,
        'selected_count': selected_count,
        'rejected_count': rejected_count,
        'pending_count': pending_count,
    }
    return render(request, 'interviews/interviews.html', context)
