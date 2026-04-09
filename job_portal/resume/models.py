from django.conf import settings
from django.db import models


class UserResumePDF(models.Model):
    """Stores an uploaded PDF resume per user (file on disk under MEDIA_ROOT)."""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='resume_pdf',
    )
    file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Resume PDF — {self.user}'


class Resume(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='resume', null=True, blank=True)
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    skills = models.TextField(blank=True)
    education = models.TextField(blank=True)
    projects = models.TextField(blank=True)
    experience = models.TextField(blank=True)
    achievements = models.TextField(blank=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}'s Resume"

class ResumeAnalysis(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='resume_analysis')
    score = models.IntegerField(default=0)
    extracted_skills = models.TextField(blank=True)
    missing_skills = models.TextField(blank=True)
    job_recommendations = models.TextField(blank=True)
    suggestions = models.TextField(blank=True)
    analyzed_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Analysis for {self.user.username} - Score: {self.score}"
