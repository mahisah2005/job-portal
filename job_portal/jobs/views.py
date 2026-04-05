from collections import defaultdict

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Job

TRENDING_SKILLS = [
    'Python',
    'AI / Machine Learning',
    'Data Science',
    'Web Development',
    'Cloud (AWS / Azure)',
    'DevOps',
    'Cybersecurity',
]

SALARY_INSIGHTS = [
    {'role': 'Software Engineer', 'avg_salary': '$85,000 – $130,000'},
    {'role': 'Data Scientist', 'avg_salary': '$95,000 – $145,000'},
    {'role': 'Full-Stack Developer', 'avg_salary': '$80,000 – $120,000'},
    {'role': 'DevOps Engineer', 'avg_salary': '$90,000 – $135,000'},
    {'role': 'Product Manager', 'avg_salary': '$100,000 – $160,000'},
    {'role': 'UI/UX Designer', 'avg_salary': '$70,000 – $110,000'},
]


def _skills_to_set(skills_string):
    """Turn a comma-separated skills string into a set of lowercase tokens."""
    if not skills_string or not skills_string.strip():
        return set()
    return {s.strip().lower() for s in skills_string.split(',') if s.strip()}


def market_trends(request):
    """
    Market trends: static skills & salary data, plus jobs grouped by location.
    Optional ?location= filter (matches job.location, case-insensitive contains).
    """
    location_filter = (request.GET.get('location') or '').strip()

    jobs = Job.objects.all().order_by('location', '-posted_on')
    if location_filter:
        jobs = jobs.filter(location__icontains=location_filter)

    jobs_by_location = defaultdict(list)
    for job in jobs:
        key = (job.location or '').strip() or 'Location not set'
        jobs_by_location[key].append(job)

    jobs_by_location = dict(sorted(jobs_by_location.items(), key=lambda x: x[0].lower()))

    distinct_locations = sorted(
        {((j.location or '').strip() or 'Location not set') for j in Job.objects.all()},
        key=str.lower,
    )

    return render(
        request,
        'market_trends.html',
        {
            'trending_skills': TRENDING_SKILLS,
            'salary_insights': SALARY_INSIGHTS,
            'jobs_by_location': jobs_by_location,
            'distinct_locations': distinct_locations,
            'location_filter': location_filter,
        },
    )


@login_required(login_url='/login/')
def recommend_jobs(request):
    """POST: score jobs by overlap with user skills; match % and best matches first."""
    if request.method != 'POST':
        return redirect('dashboard')

    skills_input = request.POST.get('skills', '')
    user_skills = _skills_to_set(skills_input)

    location_choice = (request.POST.get('location') or 'All').strip()
    jobs_qs = Job.objects.all()
    if location_choice and location_choice.lower() != 'all':
        jobs_qs = jobs_qs.filter(location__icontains=location_choice)

    scored = []
    if user_skills:
        for job in jobs_qs:
            job_skills = _skills_to_set(job.skills_required)
            total_job_skills = len(job_skills)
            if total_job_skills == 0:
                continue
            common = user_skills & job_skills
            if not common:
                continue
            match_count = len(common)
            match_percentage = round((match_count / total_job_skills) * 100)
            scored.append(
                {
                    'job': job,
                    'match_count': match_count,
                    'matched_skills': sorted(common),
                    'match_percentage': match_percentage,
                }
            )

    scored.sort(key=lambda x: (-x['match_percentage'], -x['match_count']))
    return render(
        request,
        'results.html',
        {
            'matching_jobs': scored,
            'skills_entered': skills_input.strip(),
            'location_selected': location_choice,
        },
    )


def job_list(request):
    jobs = Job.objects.all().order_by('-posted_on')
    
    # Receive query parameters
    search_query = request.GET.get('search', '')
    job_type = request.GET.get('job_type', '')
    location = request.GET.get('location', '')
    skills = request.GET.get('skills', '')

    # Apply search filter
    if search_query:
        jobs = jobs.filter(Q(title__icontains=search_query) | Q(company__icontains=search_query))
        
    # Apply sidebar filters
    if job_type:
        jobs = jobs.filter(job_type=job_type)
    if location:
        jobs = jobs.filter(location__icontains=location)
    if skills:
        jobs = jobs.filter(skills_required__icontains=skills)

    context = {
        'jobs': jobs,
        'search_query': search_query,
        'selected_type': job_type,
        'selected_location': location,
        'selected_skills': skills
    }
    return render(request, 'jobs/job_list.html', context)


@login_required(login_url='/login/')
def apply_job(request, id):
    job = get_object_or_404(Job, id=id)
    
    from .models import JobApplication
    if not JobApplication.objects.filter(user=request.user, job=job).exists():
        JobApplication.objects.create(user=request.user, job=job)
        from notifications.models import Notification
        Notification.objects.create(
            user=request.user,
            message=f"Application dispatched safely. We have sent your profile to '{job.company}' for the '{job.title}' role.",
            notification_type='Job'
        )
    return redirect('jobs-list')
