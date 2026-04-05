from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Resume
from .forms import ResumeForm

@login_required
def create_resume(request):
    try:
        resume = Resume.objects.get(user=request.user)
    except Resume.DoesNotExist:
        resume = None

    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            saved_resume = form.save(commit=False)
            saved_resume.user = request.user
            saved_resume.save()
            return redirect('resume_preview')
    else:
        # Pre-fill data from user profile if not previously initialized
        initial_data = {}
        if not resume:
            initial_data = {
                'name': request.user.name,
                'email': request.user.email,
                'phone': getattr(request.user, 'phone', ''),
                'skills': getattr(request.user, 'skills', ''),
                'achievements': getattr(request.user, 'achievements', ''),
            }
        form = ResumeForm(instance=resume, initial=initial_data)

    return render(request, 'resume/create.html', {'form': form})

@login_required
def preview_resume(request):
    try:
        resume = Resume.objects.get(user=request.user)
    except Resume.DoesNotExist:
        return redirect('resume_create')
        
    return render(request, 'resume/preview.html', {'resume': resume})
