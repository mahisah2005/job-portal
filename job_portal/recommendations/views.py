from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import CourseRecommendation, CourseProgress, RecommendationFeedback
from resume.models import ResumeAnalysis


# Curated course database with various sources
COURSE_DATABASE = [
    # Python Development
    {
        'title': 'Complete Python Bootcamp',
        'description': 'Learn Python from scratch to advanced, including web development and data science.',
        'source': 'udemy',
        'difficulty': 'beginner',
        'url': 'https://www.udemy.com/course/complete-python-bootcamp/',
        'skills': ['Python', 'Programming', 'OOP'],
        'instructor': 'José Portilla',
        'rating': 4.6,
        'duration': 22,
        'is_free': False,
        'price': 14.99,
    },
    {
        'title': 'Python for Data Science',
        'description': 'Master Python for data science with pandas, numpy, and matplotlib.',
        'source': 'coursera',
        'difficulty': 'intermediate',
        'url': 'https://www.coursera.org/learn/python-data-analysis',
        'skills': ['Python', 'Data Science', 'Pandas', 'NumPy'],
        'instructor': 'University of Michigan',
        'rating': 4.5,
        'duration': 20,
        'is_free': True,
        'price': None,
    },
    {
        'title': 'Advanced Python Programming',
        'description': 'Deep dive into advanced Python concepts and best practices.',
        'source': 'youtube',
        'difficulty': 'advanced',
        'url': 'https://www.youtube.com/watch?v=HGOBQPFzWKo',
        'skills': ['Python', 'Design Patterns', 'Testing', 'Performance'],
        'instructor': 'Tech With Tim',
        'rating': 4.7,
        'duration': 8,
        'is_free': True,
        'price': None,
    },
    
    # Web Development
    {
        'title': 'The Complete JavaScript Course 2024',
        'description': 'Master JavaScript, from basics to advanced frameworks like React.',
        'source': 'udemy',
        'difficulty': 'beginner',
        'url': 'https://www.udemy.com/course/the-complete-javascript-course/',
        'skills': ['JavaScript', 'Web Development', 'React', 'Node.js'],
        'instructor': 'Jonas Schmedtmann',
        'rating': 4.8,
        'duration': 69,
        'is_free': False,
        'price': 14.99,
    },
    {
        'title': 'React Complete Guide',
        'description': 'Learn React from scratch including hooks, context, and state management.',
        'source': 'udemy',
        'difficulty': 'intermediate',
        'url': 'https://www.udemy.com/course/react-the-complete-guide/',
        'skills': ['React', 'JavaScript', 'Web Development', 'Redux'],
        'instructor': 'Maximilian Schwarzmüller',
        'rating': 4.7,
        'duration': 48,
        'is_free': False,
        'price': 14.99,
    },
    {
        'title': 'HTML & CSS Complete Guide',
        'description': 'Master HTML5 and CSS3 for building responsive web pages.',
        'source': 'youtube',
        'difficulty': 'beginner',
        'url': 'https://www.youtube.com/watch?v=mU6anWqk3SU',
        'skills': ['HTML', 'CSS', 'Web Design', 'Responsive Design'],
        'instructor': 'Traversy Media',
        'rating': 4.6,
        'duration': 12,
        'is_free': True,
        'price': None,
    },
    {
        'title': 'TypeScript Complete Guide',
        'description': 'Learn TypeScript for building scalable JavaScript applications.',
        'source': 'udemy',
        'difficulty': 'intermediate',
        'url': 'https://www.udemy.com/course/understanding-typescript/',
        'skills': ['TypeScript', 'JavaScript', 'OOP', 'Generics'],
        'instructor': 'Maximilian Schwarzmüller',
        'rating': 4.7,
        'duration': 30,
        'is_free': False,
        'price': 14.99,
    },
    
    # Database & Backend
    {
        'title': 'MySQL Complete Tutorial',
        'description': 'Master SQL and MySQL from basic queries to advanced optimizations.',
        'source': 'youtube',
        'difficulty': 'beginner',
        'url': 'https://www.youtube.com/watch?v=HXV3zeQKqGY',
        'skills': ['SQL', 'MySQL', 'Database Design', 'Queries'],
        'instructor': 'Programming with Mosh',
        'rating': 4.7,
        'duration': 6,
        'is_free': True,
        'price': None,
    },
    {
        'title': 'Django for Beginners',
        'description': 'Build web applications with Django and Python.',
        'source': 'udemy',
        'difficulty': 'beginner',
        'url': 'https://www.udemy.com/course/django-for-beginners/',
        'skills': ['Django', 'Python', 'Web Development', 'REST APIs'],
        'instructor': 'William Vincent',
        'rating': 4.5,
        'duration': 15,
        'is_free': False,
        'price': 14.99,
    },
    
    # Data Science & AI
    {
        'title': 'Machine Learning A-Z',
        'description': 'Complete guide to machine learning, deep learning, NLP, and more.',
        'source': 'udemy',
        'difficulty': 'intermediate',
        'url': 'https://www.udemy.com/course/machinelearning/',
        'skills': ['Machine Learning', 'Python', 'TensorFlow', 'Data Science'],
        'instructor': 'Kirill Eremenko',
        'rating': 4.5,
        'duration': 44,
        'is_free': False,
        'price': 14.99,
    },
    {
        'title': 'Deep Learning Specialization',
        'description': 'Master deep learning, neural networks, and AI.',
        'source': 'coursera',
        'difficulty': 'advanced',
        'url': 'https://www.coursera.org/specializations/deep-learning',
        'skills': ['Deep Learning', 'Neural Networks', 'TensorFlow', 'AI'],
        'instructor': 'Andrew Ng',
        'rating': 4.8,
        'duration': 80,
        'is_free': True,
        'price': None,
    },
    
    # DevOps & Cloud
    {
        'title': 'Docker Complete Guide',
        'description': 'Master Docker containerization for deployment and microservices.',
        'source': 'udemy',
        'difficulty': 'intermediate',
        'url': 'https://www.udemy.com/course/docker-and-kubernetes-the-complete-guide/',
        'skills': ['Docker', 'DevOps', 'Kubernetes', 'Containers'],
        'instructor': 'Stephen Grider',
        'rating': 4.6,
        'duration': 20,
        'is_free': False,
        'price': 14.99,
    },
    {
        'title': 'AWS Solutions Architect',
        'description': 'Become an AWS Solutions Architect Associate.',
        'source': 'udemy',
        'difficulty': 'advanced',
        'url': 'https://www.udemy.com/course/aws-solutions-architect/',
        'skills': ['AWS', 'Cloud', 'DevOps', 'Infrastructure'],
        'instructor': 'Adrian Cantrill',
        'rating': 4.7,
        'duration': 38,
        'is_free': False,
        'price': 14.99,
    },
]


def get_user_skills():
    """Extract user's skills from resume analysis"""
    skills = []
    try:
        resume = ResumeAnalysis.objects.filter(user=request.user).latest('analyzed_at')
        if resume.extracted_skills:
            skills = [s.strip().lower() for s in resume.extracted_skills.split(',')]
    except:
        pass
    return skills


def calculate_match_score(user_skills, course_skills):
    """Calculate how well a course matches user's skills"""
    if not user_skills or not course_skills:
        return 0
    
    user_skills_lower = [s.lower() for s in user_skills]
    course_skills_lower = [s.lower() for s in course_skills]
    
    # Count matching skills
    matches = sum(1 for skill in course_skills_lower if any(u_skill in skill or skill in u_skill for u_skill in user_skills_lower))
    
    # Calculate percentage
    match_percentage = (matches / len(course_skills_lower)) * 100 if course_skills_lower else 0
    return int(match_percentage)


@login_required
def generate_recommendations(request):
    """Generate AI-based course recommendations for the user"""
    
    # Get user's skills from resume
    user_skills = []
    reasons_text = "Based on your profile"
    
    try:
        from resume.models import ResumeAnalysis
        resume = ResumeAnalysis.objects.filter(user=request.user).latest('analyzed_at')
        if resume.extracted_skills:
            user_skills = [s.strip() for s in resume.extracted_skills.split(',')]
            reasons_text = f"Based on your skills: {', '.join(user_skills[:3])}"
    except:
        pass
    
    # Clear existing recommendations
    CourseRecommendation.objects.filter(user=request.user).delete()
    
    # Generate recommendations
    recommendations_list = []
    
    for course in COURSE_DATABASE:
        match_score = calculate_match_score(user_skills, course['skills'])
        
        # Only recommend courses with some relevance (or show top courses if no skills)
        if match_score > 0 or not user_skills:
            match_score = max(match_score, 20) if not user_skills else match_score
            
            recommendation = CourseRecommendation.objects.create(
                user=request.user,
                title=course['title'],
                description=course['description'],
                course_url=course['url'],
                source=course['source'],
                difficulty=course['difficulty'],
                duration_hours=course['duration'],
                skill_tags=','.join(course['skills']),
                instructor=course['instructor'],
                rating=course['rating'],
                match_percentage=match_score,
                reasons=f"{reasons_text}\nThis course covers: {', '.join(course['skills'])}",
                is_free=course['is_free'],
                price=course['price'],
            )
            recommendations_list.append(recommendation)
    
    # Sort by match percentage
    recommendations_list.sort(key=lambda x: x.match_percentage, reverse=True)
    
    return redirect('course_recommendations')


@login_required
def course_recommendations(request):
    """Display recommended courses for the user"""
    
    # Get recommendations, generate if none exist
    recommendations = CourseRecommendation.objects.filter(user=request.user).order_by('-match_percentage')
    
    if not recommendations.exists():
        generate_recommendations(request)
        recommendations = CourseRecommendation.objects.filter(user=request.user).order_by('-match_percentage')
    
    # Get progress tracking for each recommendation
    recommendation_data = []
    for rec in recommendations:
        try:
            progress = CourseProgress.objects.get(user=request.user, recommendation=rec)
        except CourseProgress.DoesNotExist:
            progress = None
        
        recommendation_data.append({
            'recommendation': rec,
            'progress': progress,
        })
    
    context = {
        'recommendations': recommendation_data,
        'total_recommendations': recommendations.count(),
    }
    
    return render(request, 'recommendations/course_recommendations.html', context)


@login_required
@require_POST
def track_course_progress(request, recommendation_id):
    """Update progress on a recommended course"""
    
    recommendation = get_object_or_404(CourseRecommendation, user=request.user, id=recommendation_id)
    progress_percent = int(request.POST.get('progress', 0))
    is_completed = request.POST.get('completed') == 'true'
    notes = request.POST.get('notes', '')
    
    progress, created = CourseProgress.objects.get_or_create(
        user=request.user,
        recommendation=recommendation
    )
    
    progress.progress_percentage = progress_percent
    progress.is_completed = is_completed
    progress.notes = notes
    
    if is_completed and not progress.completed_at:
        from django.utils import timezone
        progress.completed_at = timezone.now()
    
    progress.save()
    
    return redirect('course_recommendations')


@login_required
@require_POST
def submit_feedback(request, recommendation_id):
    """Submit feedback on a course recommendation"""
    
    recommendation = get_object_or_404(CourseRecommendation, user=request.user, id=recommendation_id)
    feedback_type = request.POST.get('feedback_type', 'helpful')
    comment = request.POST.get('comment', '')
    
    feedback, created = RecommendationFeedback.objects.update_or_create(
        user=request.user,
        recommendation=recommendation,
        defaults={
            'feedback_type': feedback_type,
            'comment': comment,
        }
    )
    
    return redirect('course_recommendations')


@login_required
def course_detail(request, recommendation_id):
    """View detailed information about a recommended course"""
    
    recommendation = get_object_or_404(CourseRecommendation, user=request.user, id=recommendation_id)
    
    try:
        progress = CourseProgress.objects.get(user=request.user, recommendation=recommendation)
    except CourseProgress.DoesNotExist:
        progress = None
    
    try:
        feedback = RecommendationFeedback.objects.get(user=request.user, recommendation=recommendation)
    except RecommendationFeedback.DoesNotExist:
        feedback = None
    
    context = {
        'recommendation': recommendation,
        'progress': progress,
        'feedback': feedback,
    }
    
    return render(request, 'recommendations/course_detail.html', context)
