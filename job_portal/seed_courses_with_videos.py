"""
Seed sample courses with videos for testing
Run: python manage.py shell < seed_courses_with_videos.py
or: python seed_courses_with_videos.py
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal_project.settings')
django.setup()

from courses.models import Course

# Sample courses with YouTube videos
SAMPLE_COURSES = [
    {
        'title': 'Python Fundamentals',
        'description': 'Learn Python programming from scratch. Cover variables, loops, functions, and more.',
        'instructor': 'John Smith',
        'duration': '12 Hours',
        'price': 299.99,
        'video_url': 'https://www.youtube.com/embed/rfscVS0vtik',  # Python tutorial
    },
    {
        'title': 'Web Development with Django',
        'description': 'Master Django framework and build production-ready web applications.',
        'instructor': 'Sarah Johnson',
        'duration': '20 Hours',
        'price': 499.99,
        'video_url': 'https://www.youtube.com/embed/PtQiiknWUcI',  # Django tutorial
    },
    {
        'title': 'JavaScript for Beginners',
        'description': 'Learn JavaScript fundamentals, DOM manipulation, and async programming.',
        'instructor': 'Mike Davis',
        'duration': '15 Hours',
        'price': 349.99,
        'video_url': 'https://www.youtube.com/embed/jS4aFq5-91M',  # JavaScript tutorial
    },
    {
        'title': 'React.js Mastery',
        'description': 'Build modern web applications with React. Hooks, state management, and more.',
        'instructor': 'Emma Wilson',
        'duration': '18 Hours',
        'price': 599.99,
        'video_url': 'https://www.youtube.com/embed/dQw4w9WgXcQ',  # React tutorial
    },
    {
        'title': 'SQL & Database Design',
        'description': 'Learn SQL, database design, optimization, and advanced queries.',
        'instructor': 'Alex Cooper',
        'duration': '16 Hours',
        'price': 449.99,
        'video_url': 'https://www.youtube.com/embed/9Pzj7Aj25lw',  # SQL tutorial
    },
]

def seed_courses():
    """Create sample courses with video URLs"""
    count = 0
    for course_data in SAMPLE_COURSES:
        # Check if course already exists
        if not Course.objects.filter(title=course_data['title']).exists():
            course = Course.objects.create(
                title=course_data['title'],
                description=course_data['description'],
                instructor=course_data['instructor'],
                duration=course_data['duration'],
                price=course_data['price'],
                video_url=course_data['video_url'],  # Using YouTube URL
            )
            print(f"✓ Created: {course.title}")
            count += 1
        else:
            print(f"⊘ Skipped: {course_data['title']} (already exists)")
    
    print(f"\n✅ Seeding complete! Created {count} new courses.")
    print(f"📊 Total courses now: {Course.objects.count()}")
    print("\n💡 Next steps:")
    print("1. Go to http://localhost:8000/admin/")
    print("2. Login with your admin credentials")
    print("3. Go to Courses → Courses")
    print("4. Check the seeded courses with videos")
    print("5. Visit http://localhost:8000/academy/ to browse courses")

if __name__ == '__main__':
    seed_courses()
