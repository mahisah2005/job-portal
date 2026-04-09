import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal_project.settings')
django.setup()

from courses.models import Course

def seed_courses():
    courses = [
        {
            'title': 'Full Stack Web Development with Django',
            'description': 'Master professional web development using Django 4.x and React.',
            'price': 499.00,
            'instructor': 'Dr. Sarah Wilson',
            'duration': '40 Hours'
        },
        {
            'title': 'AI & Machine Learning Foundations',
            'description': 'Learn the core concepts of AI, Data Science and neural networks.',
            'price': 599.00,
            'instructor': 'Prof. James Chen',
            'duration': '35 Hours'
        },
        {
            'title': 'Cyber Security Protocol & Systems',
            'description': 'A deep dive into network security, ethical hacking and encryption.',
            'price': 450.00,
            'instructor': 'Alex Rivera',
            'duration': '25 Hours'
        },
        {
            'title': 'UI/UX Design for Modern Apps',
            'description': 'Create stunning user interfaces using Figma and design principles.',
            'price': 299.00,
            'instructor': 'Mikaela Rose',
            'duration': '15 Hours'
        },
        {
            'title': 'Enterprise Java (Spring Boot)',
            'description': 'Build scalable backend microservices for enterprise-level applications.',
            'price': 699.00,
            'instructor': 'Robert ' + 'Martin',
            'duration': '50 Hours'
        },
        {
            'title': 'DevOps: Docker & Kubernetes',
            'description': 'Modern deployment pipelines, containerization, and cloud orchestration.',
            'price': 750.00,
            'instructor': 'David Kim',
            'duration': '30 Hours'
        },
        {
            'title': 'Executive Data Analytics (Power BI)',
            'description': 'Transform raw data into professional business insights for management.',
            'price': 399.00,
            'instructor': 'Emma Thompson',
            'duration': '20 Hours'
        },
        {
            'title': 'W3Schools Official: Web Development Path',
            'description': 'Standardized curriculum by W3Schools covering HTML, CSS, JS, and premium backend architecture.',
            'price': 0.00,
            'instructor': 'W3Schools Academy',
            'duration': '60 Hours'
        }
    ]

    for c_data in courses:
        Course.objects.get_or_create(
            title=c_data['title'],
            defaults=c_data
        )
    print("Academy seeded with 4 courses.")

if __name__ == "__main__":
    seed_courses()
