from django.contrib import admin
from .models import Course, Purchase

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'price', 'duration', 'has_video', 'created_at')
    search_fields = ('title', 'instructor', 'description')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'instructor', 'duration', 'price', 'thumbnail')
        }),
        ('Video Content', {
            'fields': ('video', 'video_url'),
            'description': 'Upload video file OR paste video URL. Prefer MP4 for uploaded files. YouTube/Vimeo URLs also supported.'
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def has_video(self, obj):
        """Show if course has video content"""
        has_video = bool(obj.video) or bool(obj.video_url)
        return '✓ Yes' if has_video else '✗ No'
    has_video.short_description = 'Video'

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'purchased_at', 'transaction_id')
    list_filter = ('purchased_at', 'course')
    search_fields = ('user__username', 'transaction_id')
    readonly_fields = ('purchased_at', 'transaction_id')

