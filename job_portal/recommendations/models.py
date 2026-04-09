from django.db import models
from django.conf import settings


class CourseRecommendation(models.Model):
    """AI-recommended courses based on user skills"""
    
    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    SOURCE_CHOICES = [
        ('youtube', 'YouTube'),
        ('udemy', 'Udemy'),
        ('coursera', 'Coursera'),
        ('edx', 'edX'),
        ('linkedin_learning', 'LinkedIn Learning'),
        ('skillshare', 'Skillshare'),
        ('pluralsight', 'Pluralsight'),
        ('other', 'Other'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='course_recommendations')
    
    # Course Information
    title = models.CharField(max_length=255)
    description = models.TextField()
    course_url = models.URLField(max_length=500)
    source = models.CharField(max_length=50, choices=SOURCE_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    
    # Course Details
    duration_hours = models.IntegerField(null=True, blank=True, help_text="Estimated duration in hours")
    skill_tags = models.TextField(help_text="Comma-separated skills covered in this course")
    instructor = models.CharField(max_length=255, blank=True)
    rating = models.FloatField(null=True, blank=True, help_text="Course rating out of 5")
    
    # Recommendation Info
    match_percentage = models.IntegerField(help_text="How well this matches user's skills (0-100)")
    reasons = models.TextField(help_text="Why this course is recommended for the user")
    is_free = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Tracking
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-match_percentage', '-created_at']
        verbose_name = 'Course Recommendation'
        verbose_name_plural = 'Course Recommendations'
    
    def __str__(self):
        return f"{self.title} {self.get_difficulty_display()} - {self.get_source_display()}"


class CourseProgress(models.Model):
    """Track user's progress on recommended courses"""
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='course_progress')
    recommendation = models.ForeignKey(CourseRecommendation, on_delete=models.CASCADE, related_name='progress')
    
    progress_percentage = models.IntegerField(default=0, help_text="0-100% completion")
    is_completed = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    last_accessed = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'recommendation']
        ordering = ['-last_accessed']
    
    def __str__(self):
        return f"{self.user.username} - {self.recommendation.title} ({self.progress_percentage}%)"


class RecommendationFeedback(models.Model):
    """Collect feedback on recommendations to improve algorithm"""
    
    FEEDBACK_CHOICES = [
        ('helpful', 'Helpful'),
        ('not_helpful', 'Not Helpful'),
        ('interested', 'Interested'),
        ('already_done', 'Already Done'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='recommendation_feedback')
    recommendation = models.ForeignKey(CourseRecommendation, on_delete=models.CASCADE, related_name='feedback')
    
    feedback_type = models.CharField(max_length=50, choices=FEEDBACK_CHOICES)
    comment = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'recommendation']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.recommendation.title}: {self.get_feedback_type_display()}"
