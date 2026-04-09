from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Purchase
from django.contrib.auth.decorators import login_required
import uuid

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

@login_required
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    is_purchased = Purchase.objects.filter(user=request.user, course=course).exists()
    return render(request, 'courses/course_detail.html', {'course': course, 'is_purchased': is_purchased})

@login_required
def purchase_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if not Purchase.objects.filter(user=request.user, course=course).exists():
        Purchase.objects.create(
            user=request.user,
            course=course,
            transaction_id=str(uuid.uuid4())
        )
    return redirect('course_detail', pk=pk)

@login_required
def course_learning(request, pk):
    course = get_object_or_404(Course, pk=pk)
    # Check if purchased
    if not Purchase.objects.filter(user=request.user, course=course).exists():
        return redirect('course_detail', pk=pk)
    
    # Static modules for demo purposes
    modules = [
        {'title': 'Module 01: Core Architecture & Setup', 'duration': '45m'},
        {'title': 'Module 02: Advanced Logic Implementation', 'duration': '1h 20m'},
        {'title': 'Module 03: Deployment & Cloud Scaling', 'duration': '55m'},
    ]
    
    return render(request, 'courses/learning.html', {
        'course': course,
        'modules': modules
    })
