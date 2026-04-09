from django.db import models
from django.conf import settings

class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    thumbnail = models.ImageField(upload_to='course_thumbnails/', blank=True, null=True)
    video = models.FileField(upload_to='course_videos/', blank=True, null=True, help_text="Upload MP4 video file")
    video_url = models.URLField(max_length=500, blank=True, null=True, help_text="Or paste YouTube/Vimeo video URL")
    instructor = models.CharField(max_length=150)
    duration = models.CharField(max_length=100) # e.g. "10 Hours"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Purchase(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='course_purchases')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='purchases')
    purchased_at = models.DateTimeField(auto_now_add=True)
    transaction_id = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"
