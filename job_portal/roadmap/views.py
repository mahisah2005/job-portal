from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import CareerGoal, SkillRoadmap, RoadmapStep

ROADMAP_DATA = {
    'python_developer': {
        'title': 'Python Developer',
        'level': 'beginner',
        'duration_months': 12,
        'icon': '🐍',
        'description': 'Master Python programming and web development with Django',
        'phases': [
            {
                'phase': 'phase1',
                'title': 'Python Basics',
                'description': 'Learn Python fundamentals and get comfortable with the syntax',
                'duration_weeks': 4,
                'skills': 'Variables, Data Types, Control Flow, Functions, Loops',
                'tools': 'Python, VS Code, Git',
                'projects': 'Calculator App\nTo-Do List\nQuiz Game',
                'resources': 'Python Official Docs\nCodecademy Python Course\nReal Python Tutorials',
            },
            {
                'phase': 'phase2',
                'title': 'Object-Oriented Programming',
                'description': 'Understand OOP concepts and design patterns',
                'duration_weeks': 4,
                'skills': 'Classes, Objects, Inheritance, Polymorphism, Encapsulation',
                'tools': 'Python, UML Tool',
                'projects': 'Bank Account System\nGame Development (OOP)\nLibrary Management',
                'resources': 'OOP in Python Book\nDesign Patterns Tutorial',
            },
            {
                'phase': 'phase3',
                'title': 'Web Frameworks (Django)',
                'description': 'Learn Django for building scalable web applications',
                'duration_weeks': 6,
                'skills': 'Django Models, Views, Templates, ORM, Forms, Authentication',
                'tools': 'Django, PostgreSQL, Django REST Framework',
                'projects': 'Blog Platform\nE-Commerce Site\nSocial Network Features',
                'resources': 'Django Official Documentation\nDjango for Beginners Book\nReal Python Django Course',
            },
            {
                'phase': 'phase4',
                'title': 'Advanced & Deployment',
                'description': 'Master testing, deployment, and production practices',
                'duration_weeks': 6,
                'skills': 'Testing, Docker, CI/CD, API Development, Performance Optimization',
                'tools': 'Docker, Jenkins, AWS, PostgreSQL, Celery',
                'projects': 'Production-Ready REST API\nDocker Deployment\nCI/CD Pipeline Setup',
                'resources': 'Two Scoops of Django\nTest-Driven Development with Python\nAWS Documentation',
            },
        ]
    },
    'frontend_developer': {
        'title': 'Frontend Developer',
        'level': 'beginner',
        'duration_months': 10,
        'icon': '🎨',
        'description': 'Build beautiful, responsive web interfaces with modern frameworks',
        'phases': [
            {
                'phase': 'phase1',
                'title': 'HTML & CSS Fundamentals',
                'description': 'Master the foundation of web development',
                'duration_weeks': 3,
                'skills': 'HTML5, CSS3, Flexbox, Grid, Responsive Design',
                'tools': 'VS Code, Chrome DevTools, Git',
                'projects': 'Portfolio Website\nResponsive Landing Page\nBlog Layout',
                'resources': 'MDN Web Docs\nCSS Tricks\nFreeCodecamp HTML/CSS',
            },
            {
                'phase': 'phase2',
                'title': 'JavaScript Essentials',
                'description': 'Learn JavaScript programming fundamentals',
                'duration_weeks': 4,
                'skills': 'Variables, Functions, DOM, Events, Async/Await, Promises',
                'tools': 'Node.js, npm, Webpack',
                'projects': 'Interactive To-Do App\nWeather App (API)\nImage Gallery',
                'resources': 'JavaScript.info\nEloquent JavaScript Book\nJavaScript Mastery Course',
            },
            {
                'phase': 'phase3',
                'title': 'React Framework',
                'description': 'Master React for building modern SPAs',
                'duration_weeks': 6,
                'skills': 'Components, Hooks, State Management, Props, Routing',
                'tools': 'React, Redux, Next.js, npm',
                'projects': 'E-Commerce Store\nSocial Media Feed\nTodo App with API',
                'resources': 'React Official Docs\nReact Hooks Tutorial\nScrimba React Course',
            },
            {
                'phase': 'phase4',
                'title': 'Advanced & Performance',
                'description': 'Optimize and deploy production applications',
                'duration_weeks': 5,
                'skills': 'Performance Optimization, Testing, TypeScript, Accessibility',
                'tools': 'Jest, React Testing Library, TypeScript, Vercel',
                'projects': 'Full-Stack App\nComponent Library\nSEO-Optimized Site',
                'resources': 'Web Performance Guide\nTesting JavaScript\nTypeScript Handbook',
            },
        ]
    },
    'data_scientist': {
        'title': 'Data Scientist',
        'level': 'intermediate',
        'duration_months': 14,
        'icon': '📊',
        'description': 'Analyze data and build machine learning models',
        'phases': [
            {
                'phase': 'phase1',
                'title': 'Python & Data Basics',
                'description': 'Foundation in Python and statistics',
                'duration_weeks': 4,
                'skills': 'Python, Statistics, SQL, Data Wrangling',
                'tools': 'Python, Jupyter, Pandas, SQL',
                'projects': 'Data Cleaning Project\nSQL Queries on Real Data\nStatistical Analysis',
                'resources': 'Python for Data Analysis\nStatistics Fundamentals\nKaggle Datasets',
            },
            {
                'phase': 'phase2',
                'title': 'Data Visualization & EDA',
                'description': 'Learn to explore and visualize data',
                'duration_weeks': 3,
                'skills': 'Matplotlib, Seaborn, Plotly, EDA, Feature Engineering',
                'tools': 'Jupyter, Pandas, Numpy, Matplotlib',
                'projects': 'Exploratory Data Analysis\nInteractive Dashboards\nData Story Telling',
                'resources': 'Matplotlib Documentation\nSeaborn Tutorial\nTableau for Data Viz',
            },
            {
                'phase': 'phase3',
                'title': 'Machine Learning',
                'description': 'Build and train ML models',
                'duration_weeks': 7,
                'skills': 'Supervised Learning, Unsupervised Learning, Model Evaluation, Scikit-learn',
                'tools': 'Scikit-learn, TensorFlow, Keras',
                'projects': 'Predictive Model\nClustering Analysis\nClassification Project',
                'resources': 'Scikit-learn Documentation\nHands-On ML Book\nAndrew Ng ML Course',
            },
            {
                'phase': 'phase4',
                'title': 'Deep Learning & Deployment',
                'description': 'Advanced ML and production deployment',
                'duration_weeks': 6,
                'skills': 'Neural Networks, NLP, Computer Vision, Model Deployment',
                'tools': 'TensorFlow, PyTorch, Docker, AWS',
                'projects': 'Deep Learning Project\nNLP Classification\nModel API Deployment',
                'resources': 'Deep Learning Book\nFast.ai Course\nTensorFlow Tutorials',
            },
        ]
    },
    'devops_engineer': {
        'title': 'DevOps Engineer',
        'level': 'intermediate',
        'duration_months': 12,
        'icon': '⚙️',
        'description': 'Master infrastructure, deployment, and system operations',
        'phases': [
            {
                'phase': 'phase1',
                'title': 'Linux & Networking',
                'description': 'Foundation in servers and networking',
                'duration_weeks': 4,
                'skills': 'Linux Commands, Bash Scripting, Networking, SSH, File Systems',
                'tools': 'Linux, Bash, Networking Tools',
                'projects': 'Linux Server Setup\nBash Script Automation\nNetwork Configuration',
                'resources': 'Linux Command Line Basics\nBash Guide\nNetworking Fundamentals',
            },
            {
                'phase': 'phase2',
                'title': 'Version Control & Collaboration',
                'description': 'Master Git and team workflows',
                'duration_weeks': 3,
                'skills': 'Git, GitHub, Branching Strategies, Pull Requests, CI/CD Basics',
                'tools': 'Git, GitHub, GitLab',
                'projects': 'Repository Management\nContribution Workflow\nBranching Strategy',
                'resources': 'Git Official Documentation\nGitHub Guides\nPro Git Book',
            },
            {
                'phase': 'phase3',
                'title': 'Containerization & Orchestration',
                'description': 'Learn Docker and Kubernetes',
                'duration_weeks': 6,
                'skills': 'Docker, Docker Compose, Kubernetes, Container Security',
                'tools': 'Docker, Kubernetes, Docker Hub',
                'projects': 'Docker Application\nMulti-Container Setup\nKubernetes Deployment',
                'resources': 'Docker Official Docs\nKubernetes Documentation\nLinuxAcademy Course',
            },
            {
                'phase': 'phase4',
                'title': 'Cloud & Infrastructure',
                'description': 'Cloud platforms and infrastructure automation',
                'duration_weeks': 6,
                'skills': 'AWS/GCP/Azure, Terraform, Monitoring, Logging, Security',
                'tools': 'AWS, Terraform, Prometheus, ELK Stack',
                'projects': 'AWS Infrastructure Setup\nInfrastructure as Code\nMonitoring System',
                'resources': 'AWS Architecture Course\nTerraform Official Docs\nSystem Design Interview',
            },
        ]
    },
    'mobile_developer': {
        'title': 'Mobile Developer (React Native)',
        'level': 'intermediate',
        'duration_months': 11,
        'icon': '📱',
        'description': 'Build cross-platform mobile applications',
        'phases': [
            {
                'phase': 'phase1',
                'title': 'React.js Fundamentals',
                'description': 'Strong foundation in React for web',
                'duration_weeks': 4,
                'skills': 'React, Hooks, State Management, Components, Props',
                'tools': 'React, Node.js, npm',
                'projects': 'React Web App\nComponent Library\nState Management Project',
                'resources': 'React Official Docs\nReact Hooks Guide\nScrimba React Course',
            },
            {
                'phase': 'phase2',
                'title': 'React Native Basics',
                'description': 'Learn React Native fundamentals',
                'duration_weeks': 4,
                'skills': 'React Native Components, Navigation, Platform APIs, Hot Reload',
                'tools': 'React Native, Expo, Node.js',
                'projects': 'Simple Mobile App\nNavigation Setup\nAPI Integration',
                'resources': 'React Native Documentation\nExpo Guide\nNet Ninja Course',
            },
            {
                'phase': 'phase3',
                'title': 'Building Real Apps',
                'description': 'Build production-ready mobile apps',
                'duration_weeks': 5,
                'skills': 'Firebase, Authentication, Push Notifications, Offline Storage',
                'tools': 'Firebase, Redux, AsyncStorage, Stripe',
                'projects': 'E-Commerce App\nChat Application\nFood Delivery App',
                'resources': 'Firebase Documentation\nRedux in React Native\nApp Design Patterns',
            },
            {
                'phase': 'phase4',
                'title': 'Advanced & Deployment',
                'description': 'Performance, testing, and app stores',
                'duration_weeks': 4,
                'skills': 'Testing, Performance Optimization, App Store Deployment, CI/CD',
                'tools': 'Jest, TestFlight, Google Play Console, Fastlane',
                'projects': 'Production App\nApp Store Submission\nCI/CD Pipeline',
                'resources': 'React Native Performance\nApp Store Guidelines\nFastlane Guide',
            },
        ]
    },
}


@login_required
def roadmap_list(request):
    """List all career goals and user's roadmaps"""
    career_goals = CareerGoal.objects.all()
    user_roadmaps = request.user.skill_roadmaps.all()
    
    return render(request, 'roadmap/roadmap_list.html', {
        'career_goals': career_goals,
        'user_roadmaps': user_roadmaps,
    })


@login_required
def select_career_goal(request):
    """Career goal selection page"""
    if request.method == 'POST':
        goal_key = request.POST.get('goal')
        if goal_key in ROADMAP_DATA:
            return redirect('generate_roadmap', goal_key=goal_key)
    
    # Get or create predefined goals
    goals_display = [
        {
            'key': key,
            'title': data['title'],
            'icon': data['icon'],
            'level': data['level'],
            'duration': data['duration_months'],
            'description': data['description']
        }
        for key, data in ROADMAP_DATA.items()
    ]
    
    return render(request, 'roadmap/select_goal.html', {
        'goals': goals_display,
    })


@login_required
def generate_roadmap(request, goal_key):
    """Generate roadmap for selected career goal"""
    
    if goal_key not in ROADMAP_DATA:
        return redirect('roadmap_list')
    
    goal_data = ROADMAP_DATA[goal_key]
    
    # Check if user already has this roadmap
    try:
        career_goal = CareerGoal.objects.get(title=goal_data['title'])
    except CareerGoal.DoesNotExist:
        # Create career goal if doesn't exist
        career_goal = CareerGoal.objects.create(
            title=goal_data['title'],
            description=goal_data['description'],
            icon=goal_data['icon'],
            level=goal_data['level'],
            duration_months=goal_data['duration_months'],
        )
    
    # Get or create roadmap
    roadmap, created = SkillRoadmap.objects.get_or_create(
        user=request.user,
        career_goal=career_goal,
    )
    
    # Create steps if new roadmap
    if created:
        for idx, phase_data in enumerate(goal_data['phases'], 1):
            RoadmapStep.objects.create(
                roadmap=roadmap,
                phase=phase_data['phase'],
                order=idx,
                title=phase_data['title'],
                description=phase_data['description'],
                duration_weeks=phase_data['duration_weeks'],
                skills=phase_data['skills'],
                tools=phase_data['tools'],
                projects=phase_data['projects'],
                resources=phase_data['resources'],
            )
    
    return redirect('roadmap_detail', pk=roadmap.id)


@login_required
def roadmap_detail(request, pk):
    """View roadmap with timeline"""
    roadmap = get_object_or_404(SkillRoadmap, pk=pk, user=request.user)
    steps = roadmap.steps.all().order_by('order')
    
    # Calculate timeline
    timeline_data = []
    current_week = 0
    for step in steps:
        timeline_data.append({
            'step': step,
            'start_week': current_week,
            'end_week': current_week + step.duration_weeks,
        })
        current_week += step.duration_weeks
    
    return render(request, 'roadmap/roadmap_detail.html', {
        'roadmap': roadmap,
        'steps': steps,
        'timeline_data': timeline_data,
        'total_weeks': current_week,
    })


@login_required
@require_POST
def complete_step(request, pk, step_id):
    """Mark step as completed"""
    roadmap = get_object_or_404(SkillRoadmap, pk=pk, user=request.user)
    step = get_object_or_404(RoadmapStep, pk=step_id, roadmap=roadmap)
    
    step.mark_complete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'progress': roadmap.progress_percentage,
            'status': roadmap.status,
        })
    
    return redirect('roadmap_detail', pk=pk)


@login_required
def delete_roadmap(request, pk):
    """Delete a roadmap"""
    roadmap = get_object_or_404(SkillRoadmap, pk=pk, user=request.user)
    roadmap.delete()
    return redirect('roadmap_list')

