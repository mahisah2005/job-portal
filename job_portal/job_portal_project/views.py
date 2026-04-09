from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.conf import settings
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

def chatbot_view(request):
    if request.method == 'POST':
        user_message = request.POST.get('message', '').lower()
        if not user_message:
            return JsonResponse({'error': 'No message provided'})
        
        # --- Heuristic Fallback System ---
        # This allows the bot to work even if the API Key is missing for the presentation.
        if "job" in user_message or "search" in user_message:
            return JsonResponse({'response': "I can help you find jobs! You can visit the 'Jobs' section to filter by Government or Private sectors, or use the Analyze tool on your Dashboard."})
        elif "course" in user_message or "learn" in user_message or "academy" in user_message:
            return JsonResponse({'response': "Check out our 'Skill Academy'! We offer professional courses in Django, AI, and Cyber Security to help you get placed."})
        elif "resume" in user_message:
            return JsonResponse({'response': "You can upload your PDF resume in the Cloud Portfolio section of your Dashboard. Our AI will use it to match you with recruiters."})
        elif "hi" == user_message or "hello" in user_message:
            return JsonResponse({'response': "Hello! I am the Talentis Assistant. I'm here to help you navigate the placement portal. What can I do for you today?"})
        elif "usn" in user_message:
            return JsonResponse({'response': "Your USN is your primary identifier on Talentis. Ensure it matches your University records for verified placements."})
        
        # --- Attempt OpenAI if Key exists ---
        api_key = getattr(settings, 'OPENAI_API_KEY', None)
        if api_key:
            try:
                import openai
                openai.api_key = api_key
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant for Talentis, a premium job portal for GM University. Help users with job search, academy courses, and dashboard features."},
                        {"role": "user", "content": user_message}
                    ],
                    max_tokens=150
                )
                return JsonResponse({'response': response.choices[0].message.content.strip()})
            except Exception as e:
                # If OpenAI fails, we still return the fallback message
                return JsonResponse({'response': "I'm currently operating in low-power mode, but I can still answer basic questions! You can find jobs in the 'Jobs' tab or courses in the 'Academy'."})
        
        # Final Fallback
        return JsonResponse({'response': "That's an interesting question! For the most accurate help, I recommend checking the 'About' section or contacting our support team via the Dashboard."})

    return JsonResponse({'error': 'Invalid request method'})
