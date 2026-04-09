from django.contrib import admin
from .models import LeaderboardEntry, StudentAchievement


@admin.register(LeaderboardEntry)
class LeaderboardEntryAdmin(admin.ModelAdmin):
    list_display = ('rank', 'user', 'total_score', 'skills_score', 'resume_score', 'activity_score', 'last_updated')
    list_filter = ('rank', 'last_updated')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
    readonly_fields = ('rank', 'total_score', 'last_updated', 'created_at')
    
    fieldsets = (
        ('User', {
            'fields': ('user',)
        }),
        ('Ranking', {
            'fields': ('rank', 'total_score')
        }),
        ('Scores', {
            'fields': ('skills_score', 'resume_score', 'activity_score')
        }),
        ('Activity Metrics', {
            'fields': ('profile_completeness', 'job_applications', 'courses_completed', 'projects_completed')
        }),
        ('Timestamps', {
            'fields': ('last_updated', 'created_at'),
            'classes': ('collapse',)
        }),
    )
    
    def has_add_permission(self, request):
        return False  # Entries are auto-created


@admin.register(StudentAchievement)
class StudentAchievementAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'user', 'achievement_type', 'points', 'earned_at')
    list_filter = ('achievement_type', 'earned_at')
    search_fields = ('user__username', 'title')
    readonly_fields = ('earned_at',)
    
    fieldsets = (
        ('Achievement', {
            'fields': ('user', 'achievement_type', 'title', 'description', 'icon', 'points')
        }),
        ('Metadata', {
            'fields': ('earned_at',),
            'classes': ('collapse',)
        }),
    )

