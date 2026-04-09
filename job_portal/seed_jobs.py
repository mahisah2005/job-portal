import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal_project.settings')
django.setup()

from jobs.models import Job

def seed_jobs():
    Job.objects.all().delete()
    
    jobs = [
        {
            'title': 'Junior Python Developer',
            'company': 'TechStream India',
            'job_type': 'Private',
            'employment_type': 'Full-time',
            'location': 'Bangalore, KA',
            'salary': '₹6,00,000 - ₹8,00,000',
            'skills_required': 'Python, Django, SQL',
            'description': 'Help build next-gen streaming platforms using Python and Django.'
        },
        {
            'title': 'AI Research Intern',
            'company': 'Neural Systems',
            'job_type': 'Private',
            'employment_type': 'Internship',
            'location': 'Remote',
            'salary': '₹25,000 / month',
            'skills_required': 'Python, Machine Learning, Research',
            'description': 'Participate in cutting edge AI research at our labs.'
        },
        {
            'title': 'Assistant Engineer (Technical)',
            'company': 'KPTCL Government',
            'job_type': 'Government',
            'employment_type': 'Full-time',
            'location': 'Hubballi, KA',
            'salary': '₹45,000 - ₹90,000',
            'skills_required': 'Electronics, Power Systems',
            'description': 'Maintenance and operation of power substations across Hubballi.'
        },
        {
            'title': 'Web Development Intern',
            'company': 'Creative Web Solutions',
            'job_type': 'Private',
            'employment_type': 'Internship',
            'location': 'Dharwad, KA',
            'salary': '₹15,000 / month',
            'skills_required': 'HTML, CSS, JavaScript, React',
            'description': 'Build responsive front-end components for global clients.'
        },
        {
            'title': 'Full Stack Developer',
            'company': 'Global Systems',
            'job_type': 'Private',
            'employment_type': 'Full-time',
            'location': 'Bangalore, KA',
            'salary': '₹12,00,000 - ₹18,00,000',
            'skills_required': 'React, Node.js, AWS, MongoDB',
            'description': 'Lead development of cloud-native enterprise applications.'
        }
    ]

    for j_data in jobs:
        Job.objects.create(**j_data)
    
    print(f"Database seeded with {len(jobs)} diverse roles.")

if __name__ == "__main__":
    seed_jobs()
