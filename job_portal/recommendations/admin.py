from django.contrib import admin
from .models import CourseRecommendation, CourseProgress, RecommendationFeedback


@admin.register(CourseRecommendation)
class CourseRecommendationAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'source', 'difficulty', 'match_percentage', 'rating', 'is_free']
    list_filter = ['source', 'difficulty', 'is_free', 'created_at']
    search_fields = ['title', 'user__username', 'skill_tags']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User & Basic Info', {
            'fields': ('user', 'title', 'source', 'difficulty')
        }),
        ('Course Details', {
            'fields': ('description', 'course_url', 'instructor', 'duration_hours', 'rating')
        }),
        ('Skills & Tags', {
            'fields': ('skill_tags',)
        }),
        ('Recommendation Data', {
            'fields': ('match_percentage', 'reasons')
        }),
        ('Pricing', {
            'fields': ('is_free', 'price')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CourseProgress)
class CourseProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'recommendation', 'progress_percentage', 'is_completed', 'last_accessed']
    list_filter = ['is_completed', 'started_at']
    search_fields = ['user__username', 'recommendation__title']
    readonly_fields = ['started_at', 'last_accessed']
    
    fieldsets = (
        ('User & Course', {
            'fields': ('user', 'recommendation')
        }),
        ('Progress', {
            'fields': ('progress_percentage', 'is_completed', 'completed_at')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Tracking', {
            'fields': ('started_at', 'last_accessed'),
            'classes': ('collapse',)
        }),
    )


@admin.register(RecommendationFeedback)
class RecommendationFeedbackAdmin(admin.ModelAdmin):
    list_display = ['user', 'recommendation', 'feedback_type', 'created_at']
    list_filter = ['feedback_type', 'created_at']
    search_fields = ['user__username', 'recommendation__title', 'comment']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('User & Recommendation', {
            'fields': ('user', 'recommendation')
        }),
        ('Feedback', {
            'fields': ('feedback_type', 'comment')
        }),
        ('Tracking', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
