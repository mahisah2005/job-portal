from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Job, JobApplication, SavedJob
from resume.models import UserResumePDF, ResumeAnalysis
from django.db.models import Q

def job_list(request):
    """Main job search and recommendation page"""
    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    emp_type = request.GET.get('type', '')
    
    jobs = Job.objects.all()
    
    # 1. Apply Filters
    if query:
        jobs = jobs.filter(Q(title__icontains=query) | Q(skills_required__icontains=query))
    if location:
        jobs = jobs.filter(location__icontains=location)
    if emp_type:
        jobs = jobs.filter(employment_type=emp_type)
        
    # 2. Recommendation Logic (Smart Sorting)
    # If user is logged in, prioritize jobs that match their skills
    recommended_jobs = []
    if request.user.is_authenticated:
        analysis = ResumeAnalysis.objects.filter(user=request.user).first()
        if analysis:
            user_skills = [s.strip().lower() for s in analysis.extracted_skills.split(',') if s.strip()]
            
            # Simple scoring: count matching skills
            scored_jobs = []
            for job in jobs:
                job_skills = [s.strip().lower() for s in job.skills_required.split(',') if s.strip()]
                matches = len(set(user_skills) & set(job_skills))
                scored_jobs.append((matches, job))
            
            # Sort by matches descending
            scored_jobs.sort(key=lambda x: x[0], reverse=True)
            jobs = [j[1] for j in scored_jobs]
            
    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'query': query,
        'location': location,
        'type': emp_type
    })

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    JobApplication.objects.get_or_create(user=request.user, job=job)
    return JsonResponse({'success': True, 'message': f'Application sent to {job.company}'})

@login_required
def save_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    saved, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        saved.delete()
        return JsonResponse({'success': True, 'status': 'removed'})
    return JsonResponse({'success': True, 'status': 'saved'})

@login_required
def get_recommendations_api(request):
    """API endpoint for the recommender"""
    analysis = ResumeAnalysis.objects.filter(user=request.user).first()
    if not analysis:
        return JsonResponse({'jobs': []})
        
    user_skills = [s.strip().lower() for s in analysis.extracted_skills.split(',') if s.strip()]
    jobs = Job.objects.all()
    
    recommended = []
    for job in jobs:
        job_skills = [s.strip().lower() for s in job.skills_required.split(',') if s.strip()]
        if set(user_skills) & set(job_skills):
            recommended.append({
                'id': job.id,
                'title': job.title,
                'company': job.company,
                'location': job.location,
                'salary': job.salary
            })
            
@login_required
def skill_gap_analysis(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    analysis = ResumeAnalysis.objects.filter(user=request.user).first()
    
    if not analysis:
        messages.warning(request, "Please analyze your resume first to use the Skill Gap tool.")
        return redirect('resume_analyzer')
    
    # Process Skills
    job_skills = {s.strip().lower() for s in job.skills_required.split(',') if s.strip()}
    user_skills = {s.strip().lower() for s in analysis.extracted_skills.split(',') if s.strip()}
    
    matching_skills = job_skills & user_skills
    missing_skills = job_skills - user_skills
    
    # Calculate Percentage
    match_percent = (len(matching_skills) / len(job_skills) * 100) if job_skills else 0
    
    # Recommend Courses
    from courses.models import Course
    recommended_courses = []
    for skill in missing_skills:
        course = Course.objects.filter(Q(title__icontains=skill) | Q(description__icontains=skill)).first()
        if course and course not in recommended_courses:
            recommended_courses.append(course)
            
    return render(request, 'jobs/skill_gap.html', {
        'job': job,
        'match_percent': round(match_percent),
        'matching_skills': matching_skills,
        'missing_skills': missing_skills,
        'recommended_courses': recommended_courses[:3]
    })
