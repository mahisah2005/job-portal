"""
Seed sample career goals and roadmaps for testing
Run: python manage.py shell < seed_roadmaps.py
or: python seed_roadmaps.py
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal_project.settings')
django.setup()

from roadmap.models import CareerGoal

CAREER_GOALS = [
    {
        'title': 'Python Developer',
        'description': 'Master Python programming and web development with Django',
        'icon': '🐍',
        'level': 'beginner',
        'duration_months': 12,
    },
    {
        'title': 'Frontend Developer',
        'description': 'Build beautiful, responsive web interfaces with modern frameworks',
        'icon': '🎨',
        'level': 'beginner',
        'duration_months': 10,
    },
    {
        'title': 'Data Scientist',
        'description': 'Analyze data and build machine learning models',
        'icon': '📊',
        'level': 'intermediate',
        'duration_months': 14,
    },
    {
        'title': 'DevOps Engineer',
        'description': 'Master infrastructure, deployment, and system operations',
        'icon': '⚙️',
        'level': 'intermediate',
        'duration_months': 12,
    },
    {
        'title': 'Mobile Developer (React Native)',
        'description': 'Build cross-platform mobile applications',
        'icon': '📱',
        'level': 'intermediate',
        'duration_months': 11,
    },
]

def seed_career_goals():
    """Create sample career goals"""
    count = 0
    for goal_data in CAREER_GOALS:
        if not CareerGoal.objects.filter(title=goal_data['title']).exists():
            CareerGoal.objects.create(**goal_data)
            print(f"✓ Created: {goal_data['title']}")
            count += 1
        else:
            print(f"⊘ Skipped: {goal_data['title']} (already exists)")
    
    print(f"\n✅ Seeding complete! Created {count} new career goals.")
    print(f"📊 Total career goals now: {CareerGoal.objects.count()}")
    print("\n💡 Next steps:")
    print("1. Go to http://localhost:8000/roadmap/")
    print("2. Click 'Create New Roadmap'")
    print("3. Select a career goal")
    print("4. View your personalized roadmap!")

if __name__ == '__main__':
    seed_career_goals()
