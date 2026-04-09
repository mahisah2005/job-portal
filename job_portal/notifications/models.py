from django.db import models
from django.conf import settings
from jobs.models import Job

class Notification(models.Model):
    TYPE_CHOICES = (
        ('Job', 'Job Update'),
        ('Interview', 'Interview Schedule'),
        ('Result', 'Assessment Result'),
        ('General', 'General Notice'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='General')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.notification_type}] {self.user.name} - {self.message[:30]}"


class InterviewNotification(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='interview_notifications')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, null=True, blank=True, related_name='interview_notifications')
    job_title = models.CharField(max_length=200, blank=True, null=True)
    company_name = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    interview_date = models.DateField(null=True, blank=True)
    interview_time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Interview [{self.status}] - {self.user.name} - {self.message[:30]}"
