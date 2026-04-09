from django.db import models
from django.conf import settings
from django.utils import timezone

class CareerGoal(models.Model):
    """Predefined career paths"""
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='💼', help_text="Emoji or icon name")
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    duration_months = models.IntegerField(default=12)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['level', 'title']
    
    def __str__(self):
        return f"{self.title} ({self.get_level_display()})"


class SkillRoadmap(models.Model):
    """User's generated roadmap"""
    STATUS_CHOICES = [
        ('not_started', 'Not Started'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='skill_roadmaps')
    career_goal = models.ForeignKey(CareerGoal, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    progress_percentage = models.IntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-started_at']
        unique_together = ['user', 'career_goal']
    
    def __str__(self):
        return f"{self.user.username} - {self.career_goal.title}"
    
    def calculate_progress(self):
        """Calculate progress based on completed steps"""
        total_steps = self.steps.count()
        if total_steps == 0:
            return 0
        completed_steps = self.steps.filter(is_completed=True).count()
        progress = int((completed_steps / total_steps) * 100)
        self.progress_percentage = progress
        
        if progress == 100:
            self.status = 'completed'
            self.completed_at = timezone.now()
        elif progress > 0:
            self.status = 'in_progress'
        
        self.save()
        return progress


class RoadmapStep(models.Model):
    """Individual steps in a roadmap"""
    PHASE_CHOICES = [
        ('phase1', 'Phase 1: Foundation'),
        ('phase2', 'Phase 2: Core Skills'),
        ('phase3', 'Phase 3: Advanced'),
        ('phase4', 'Phase 4: Specialization'),
    ]
    
    roadmap = models.ForeignKey(SkillRoadmap, on_delete=models.CASCADE, related_name='steps')
    phase = models.CharField(max_length=20, choices=PHASE_CHOICES)
    order = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration_weeks = models.IntegerField(default=4)
    
    # Content
    skills = models.TextField(help_text="Comma-separated list of skills")
    tools = models.TextField(blank=True, help_text="Comma-separated list of tools")
    projects = models.TextField(blank=True, help_text="Project ideas, one per line")
    resources = models.TextField(blank=True, help_text="Learning resources, one per line")
    
    # Progress tracking
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['roadmap', 'order']
        unique_together = ['roadmap', 'order']
    
    def __str__(self):
        return f"{self.roadmap.career_goal.title} - Step {self.order}: {self.title}"
    
    def mark_complete(self):
        """Mark step as completed"""
        self.is_completed = True
        self.completed_at = timezone.now()
        self.save()
        self.roadmap.calculate_progress()
    
    def get_skills_list(self):
        """Return skills as list"""
        return [s.strip() for s in self.skills.split(',') if s.strip()]
    
    def get_tools_list(self):
        """Return tools as list"""
        return [t.strip() for t in self.tools.split(',') if t.strip()]
    
    def get_projects_list(self):
        """Return projects as list"""
        return [p.strip() for p in self.projects.split('\n') if p.strip()]
    
    def get_resources_list(self):
        """Return resources as list"""
        return [r.strip() for r in self.resources.split('\n') if r.strip()]
