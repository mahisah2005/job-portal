from django.contrib import admin
from .models import CareerGoal, SkillRoadmap, RoadmapStep


@admin.register(CareerGoal)
class CareerGoalAdmin(admin.ModelAdmin):
    list_display = ('title', 'level', 'duration_months', 'icon')
    search_fields = ('title', 'description')
    list_filter = ('level',)
    ordering = ('level', 'title')


class RoadmapStepInline(admin.TabularInline):
    model = RoadmapStep
    extra = 0
    fields = ('order', 'phase', 'title', 'duration_weeks', 'is_completed')
    ordering = ('order',)


@admin.register(SkillRoadmap)
class SkillRoadmapAdmin(admin.ModelAdmin):
    list_display = ('user', 'career_goal', 'status', 'progress_percentage', 'started_at')
    list_filter = ('status', 'career_goal', 'started_at')
    search_fields = ('user__username', 'career_goal__title')
    readonly_fields = ('started_at', 'completed_at', 'progress_percentage')
    inlines = [RoadmapStepInline]
    ordering = ('-started_at',)


@admin.register(RoadmapStep)
class RoadmapStepAdmin(admin.ModelAdmin):
    list_display = ('roadmap', 'order', 'title', 'phase', 'duration_weeks', 'is_completed')
    list_filter = ('phase', 'is_completed', 'roadmap__career_goal')
    search_fields = ('title', 'roadmap__user__username')
    readonly_fields = ('completed_at',)
    ordering = ('roadmap', 'order')
