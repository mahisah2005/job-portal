from django.db import models
from django.conf import settings
from django.utils import timezone


class LeaderboardEntry(models.Model):
    """User leaderboard ranking based on skills, resume, and activity"""
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='leaderboard_entry')
    
    # Ranking
    rank = models.IntegerField(default=0)  # 1-based rank
    
    # Scores (0-100 scale)
    skills_score = models.IntegerField(default=0, help_text="Based on skills from resume")
    resume_score = models.IntegerField(default=0, help_text="Resume quality score")
    activity_score = models.IntegerField(default=0, help_text="Based on user activity")
    
    # Calculated total
    total_score = models.IntegerField(default=0, help_text="Weighted total of all scores")
    
    # Activity metrics
    profile_completeness = models.IntegerField(default=0, help_text="0-100% profile completion")
    job_applications = models.IntegerField(default=0, help_text="Total job applications")
    courses_completed = models.IntegerField(default=0, help_text="Courses completed")
    projects_completed = models.IntegerField(default=0, help_text="Roadmap steps completed")
    
    # Timestamps
    last_updated = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['rank']
        verbose_name = 'Leaderboard Entry'
        verbose_name_plural = 'Leaderboard Entries'
    
    def __str__(self):
        return f"#{self.rank} {self.user.username} ({self.total_score}pts)"
    
    def calculate_scores(self):
        """Recalculate all scores based on user activity"""
        from resume.models import ResumeAnalysis
        from jobs.models import JobApplication
        from courses.models import Purchase
        from roadmap.models import SkillRoadmap
        
        # 1. Calculate Skills Score (0-100)
        try:
            resume = ResumeAnalysis.objects.filter(user=self.user).latest('analyzed_at')
            skills_count = len(resume.extracted_skills.split(',')) if resume.extracted_skills else 0
            # Max 20 skills = 100 points
            self.skills_score = min(100, (skills_count / 20) * 100)
        except ResumeAnalysis.DoesNotExist:
            self.skills_score = 0
        
        # 2. Calculate Resume Score (0-100)
        try:
            resume = ResumeAnalysis.objects.filter(user=self.user).latest('analyzed_at')
            # Parse percentage from analysis remarks if available
            if resume.analysis_remarks:
                # Extract percentage if present
                import re
                match = re.search(r'(\d+)%', resume.analysis_remarks)
                self.resume_score = int(match.group(1)) if match else 50
            else:
                self.resume_score = 50
        except ResumeAnalysis.DoesNotExist:
            self.resume_score = 0
        
        # 3. Calculate Activity Score (0-100)
        job_apps = JobApplication.objects.filter(user=self.user).count()
        courses = Purchase.objects.filter(user=self.user).count()
        
        # Get roadmap progress
        roadmaps = SkillRoadmap.objects.filter(user=self.user)
        avg_progress = 0
        if roadmaps.exists():
            avg_progress = sum(r.progress_percentage for r in roadmaps) / roadmaps.count()
        
        # Activity formula
        activity_points = 0
        activity_points += min(40, job_apps * 4)  # Max 40 points from applications
        activity_points += min(30, courses * 15)  # Max 30 points from courses
        activity_points += min(30, (avg_progress / 100) * 30)  # Max 30 points from roadmap
        
        self.activity_score = min(100, activity_points)
        
        # 4. Store activity metrics
        self.job_applications = job_apps
        self.courses_completed = courses
        
        try:
            roadmap = roadmaps.first()
            if roadmap:
                completed_steps = roadmap.steps.filter(is_completed=True).count()
                self.projects_completed = completed_steps
        except:
            self.projects_completed = 0
        
        # 5. Calculate profile completeness (0-100)
        profile_fields = 0
        max_fields = 0
        
        # Check basic fields
        if self.user.first_name:
            profile_fields += 1
        if self.user.last_name:
            profile_fields += 1
        max_fields += 2
        
        # Check profile fields if exists
        try:
            from accounts.models import CustomUser
            user = CustomUser.objects.get(pk=self.user.pk)
            if hasattr(user, 'usn') and user.usn:
                profile_fields += 1
            max_fields += 1
            if hasattr(user, 'professional_title'):
                profile_fields += 1
                max_fields += 1
        except:
            pass
        
        # Check if has resume
        if hasattr(self.user, 'resume_pdf') and self.user.resume_pdf:
            profile_fields += 1
        max_fields += 1
        
        # Check if has job applications (shows engagement)
        if job_apps > 0:
            profile_fields += 1
        max_fields += 1
        
        self.profile_completeness = int((profile_fields / max_fields) * 100) if max_fields > 0 else 0
        
        # 6. Calculate Total Score (Weighted)
        # Weights: 30% skills + 30% resume + 40% activity
        self.total_score = int(
            (self.skills_score * 0.30) +
            (self.resume_score * 0.30) +
            (self.activity_score * 0.40)
        )
        
        self.last_updated = timezone.now()
        self.save()
        
        return self.total_score


class StudentAchievement(models.Model):
    """Track special achievements/badges for students"""
    
    ACHIEVEMENT_TYPES = [
        ('first_job_app', 'First Job Application'),
        ('five_applications', '5 Job Applications'),
        ('ten_applications', '10 Job Applications'),
        ('resume_complete', 'Complete Resume'),
        ('course_completed', 'Course Completed'),
        ('milestone_rank', 'Top 10 Ranked'),
        ('skill_master', 'Skill Master (5+ skills)'),
        ('activity_streak', '7-Day Active Streak'),
        ('roadmap_complete', 'Roadmap Completed'),
        ('top_ranked', 'Top Ranked User'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_achievements')
    achievement_type = models.CharField(max_length=50, choices=ACHIEVEMENT_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=10, default='🏆', help_text="Emoji icon")
    points = models.IntegerField(default=10)
    earned_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-earned_at']
        verbose_name = 'Student Achievement'
        verbose_name_plural = 'Student Achievements'
        unique_together = ['user', 'achievement_type']  # One of each type per user
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"

