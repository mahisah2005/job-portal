from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from resume.models import UserResumePDF


def home(request):
    return render(request, 'home.html')


@login_required(login_url='/login/')
def dashboard(request):
    if request.method == 'POST':
        upload = request.FILES.get('resume')
        if upload:
            if not upload.name.lower().endswith('.pdf'):
                messages.error(request, 'Please upload a PDF file only.')
            else:
                resume_obj, _ = UserResumePDF.objects.get_or_create(user=request.user)
                resume_obj.file.save(upload.name, upload, save=True)
                messages.success(request, 'Your resume (PDF) was saved successfully.')
        else:
            messages.warning(request, 'Please choose a PDF file to upload.')
        return redirect('dashboard')

    resume_pdf = UserResumePDF.objects.filter(user=request.user).first()
    return render(request, 'dashboard.html', {'resume_pdf': resume_pdf})


def about(request):
    return render(request, 'about.html')
