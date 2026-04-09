from django.contrib import admin
from .models import Notification, InterviewNotification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'notification_type', 'is_read', 'created_at']
    list_filter = ['notification_type', 'is_read', 'created_at']
    search_fields = ['user__name', 'message']
    readonly_fields = ['created_at']

@admin.register(InterviewNotification)
class InterviewNotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'job_title', 'company_name', 'status', 'interview_date', 'created_at']
    list_filter = ['status', 'interview_date', 'created_at']
    search_fields = ['user__name', 'job_title', 'company_name', 'message']
    readonly_fields = ['created_at']
    fields = ['user', 'job_title', 'company_name', 'message', 'interview_date', 'interview_time', 'status', 'created_at']
    ordering = ['-created_at']
