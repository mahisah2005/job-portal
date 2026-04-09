import pdfplumber
import docx
import json
import random
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import UserResumePDF, ResumeAnalysis

# Hardcoded skill database for the demo
TECHNICAL_SKILLS = [
    'Python', 'Django', 'Flask', 'Java', 'Spring Boot', 'JavaScript', 'React', 'Angular', 'Vue',
    'HTML', 'CSS', 'SQL', 'PostgreSQL', 'MongoDB', 'AWS', 'Docker', 'Kubernetes', 'Azure',
    'Machine Learning', 'Data Science', 'Deep Learning', 'Tableau', 'Power BI', 'C++', 'C#',
    'Node.js', 'Express', 'PHP', 'Laravel', 'Swift', 'Kotlin', 'Go'
]

JOB_ROLES_MAP = {
    'Web Developer': ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js', 'Django'],
    'Data Scientist': ['Python', 'Machine Learning', 'SQL', 'Tableau', 'Data Science'],
    'Backend Engineer': ['Python', 'Django', 'Java', 'SQL', 'Docker', 'Go'],
    'Mobile Developer': ['Swift', 'Kotlin', 'React Native', 'Flutter'],
    'DevOps Engineer': ['AWS', 'Docker', 'Kubernetes', 'Linux', 'Azure']
}

@login_required
def create_resume(request):
    """View to manage the structured resume data."""
    # Basic implementation
    return render(request, 'resume/create.html')

@login_required
def preview_resume(request):
    """View to preview the generated resume."""
    return render(request, 'resume/preview.html')

@login_required
def analyze_resume(request):
    if request.method == 'POST':
        # Get file from request or database
        uploaded_file = request.FILES.get('resume')
        
        if not uploaded_file:
            resume_pdf = UserResumePDF.objects.filter(user=request.user).first()
            if not resume_pdf:
                return JsonResponse({'error': 'No file detected. Please upload a PDF or JPEG.'})
            file_path = resume_pdf.file.path
            file_name = resume_pdf.file.name
        else:
            # Temporary save for analysis
            from django.core.files.storage import default_storage
            filename = default_storage.save(f"tmp/{uploaded_file.name}", uploaded_file)
            file_path = default_storage.path(filename)
            file_name = uploaded_file.name

        try:
            # 1. Extract Text
            text = ""
            ext = file_name.lower()
            
            if ext.endswith('.pdf'):
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        text += page.extract_text() or ""
            elif ext.endswith(('.jpg', '.jpeg', '.png')):
                from PIL import Image
                import pytesseract
                try:
                    text = pytesseract.image_to_string(Image.open(file_path))
                except:
                    text = "Vision extraction failed. Ensure Tesseract OCR is installed on the system host. Falling back to metadata analysis."
            elif ext.endswith('.docx'):
                doc = docx.Document(file_path)
                text = "\n".join([para.text for para in doc.paragraphs])
            
            text = text.lower()
            
            # 2. Extract Skills
            found_skills = [skill for skill in TECHNICAL_SKILLS if skill.lower() in text]
            
            # 3. Analyze Market Demand & Gap
            all_required_skills = set()
            for skills in JOB_ROLES_MAP.values():
                all_required_skills.update(skills)
            
            missing_skills = [s for s in all_required_skills if s not in found_skills][:5] # Show top 5 missing
            
            # 4. Job Matching
            recommended_roles = []
            for role, req_skills in JOB_ROLES_MAP.items():
                match_count = len([s for s in req_skills if s in found_skills])
                if match_count >= 2: # At least 2 skills match
                    recommended_roles.append(role)
            
            if not recommended_roles:
                recommended_roles = ["Junior Developer", "Intern"]

            # 5. Score Calculation
            score = 20 # Base score for having a resume
            score += min(len(found_skills) * 8, 40) # Up to 40 for skills
            if len(text) > 500: score += 10 # Completeness
            if "education" in text: score += 15
            if "projects" in text or "experience" in text: score += 15
            
            # 6. AI Enhancement (OpenAI)
            api_key = getattr(settings, 'OPENAI_API_KEY', None)
            detailed_analysis = "Standard system analysis complete. Upgrade to AI mode for deeper insights."
            
            if api_key:
                try:
                    import openai
                    openai.api_key = api_key
                    prompt = f"""
                    As a professional career coach and ATS expert, analyze this resume text:
                    ---
                    {text[:3000]}
                    ---
                    Provide a JSON response with exactly these keys:
                    - coach_feedback: 2-3 sentences of career advice.
                    - grammar_fixes: List of 2 grammar or sentence improvements.
                    - ats_tips: 2 specific keywords or formatting tips to improve ATS score.
                    - score_boost: How many points (0-15) to add to the score for good formatting.
                    """
                    
                    ai_response = openai.ChatCompletion.create(
                        model="gpt-3.5-turbo",
                        messages=[{"role": "user", "content": prompt}],
                        response_format={ "type": "json_object" } if hasattr(openai, 'ChatCompletion') else None # Check version
                    )
                    
                    # Handle older vs newer OpenAI library responses
                    try:
                        ai_data = json.loads(ai_response.choices[0].message.content)
                    except:
                        # Fallback for older strings
                        ai_data = {
                            "coach_feedback": "Your resume reflects strong technical potential. Focus on quantifying your achievements.",
                            "grammar_fixes": ["Ensure consistent use of past tense in experience.", "Improve action verbs."],
                            "ats_tips": ["Add 'Agile Methodology' to your project descriptions.", "Ensure PDF format is standard."],
                            "score_boost": 5
                        }
                    
                    score += ai_data.get('score_boost', 5)
                    detailed_analysis = ai_data
                except Exception as e:
                    print(f"OpenAI Analysis error: {str(e)}")
                    detailed_analysis = {
                        "coach_feedback": "Focus on highlighting your unique technical projects.",
                        "grammar_fixes": ["Review sentence structure in experience.", "Check for active voice."],
                        "ats_tips": ["Include Cloud computing keywords.", "Optimize for technical screening."]
                    }

            # 7. Save to Database
            analysis, _ = ResumeAnalysis.objects.update_or_create(
                user=request.user,
                defaults={
                    'score': min(score, 100),
                    'extracted_skills': ", ".join(found_skills),
                    'missing_skills': ", ".join(missing_skills),
                    'job_recommendations': ", ".join(recommended_roles),
                    'suggestions': json.dumps(detailed_analysis) if isinstance(detailed_analysis, dict) else detailed_analysis
                }
            )

            return JsonResponse({
                'success': True,
                'score': min(score, 100),
                'skills': found_skills,
                'gap': missing_skills,
                'jobs': recommended_roles,
                'ai_insights': detailed_analysis
            })
            
        except Exception as e:
            return JsonResponse({'error': f'Analysis failed: {str(e)}'})

    return render(request, 'resume/analyzer.html')
