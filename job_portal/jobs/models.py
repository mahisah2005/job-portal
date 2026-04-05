from django.conf import settings
from django.db import models

class Job(models.Model):
    JOB_TYPE_CHOICES = (
        ('Government', 'Government'),
        ('Private', 'Private'),
    )
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    job_type = models.CharField(max_length=50, choices=JOB_TYPE_CHOICES)
    location = models.CharField(max_length=150)
    salary = models.CharField(max_length=100)
    skills_required = models.CharField(max_length=255)
    description = models.TextField()
    posted_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} at {self.company}"

class JobApplication(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applied_on = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='Pending')

    def __str__(self):
        return f"{self.user.name} -> {self.job.title}"
