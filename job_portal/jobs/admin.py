from django.contrib import admin
from .models import Job, JobApplication

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'job_type', 'salary', 'posted_on']
    list_filter = ['job_type', 'location', 'posted_on']
    search_fields = ['title', 'company', 'skills_required']
    readonly_fields = ['posted_on']
    fieldsets = (
        ('Job Information', {
            'fields': ('title', 'company', 'job_type', 'location', 'salary', 'skills_required', 'description', 'posted_on')
        }),
        ('Contact Details', {
            'fields': ('contact_email', 'contact_phone', 'company_location', 'company_address', 'opening_time', 'closing_time'),
            'description': 'Company contact information (shown conditionally to applied users)'
        }),
    )

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['user', 'job_title', 'company', 'status', 'is_selected', 'applied_on']
    list_filter = ['status', 'is_selected', 'applied_on', 'job__company']
    search_fields = ['user__name', 'job__title', 'job__company']
    readonly_fields = ['applied_on']
    fields = ['user', 'job', 'status', 'is_selected', 'applied_on']
    ordering = ['-applied_on']
    
    def job_title(self, obj):
        return obj.job.title
    job_title.short_description = 'Job Title'
    
    def company(self, obj):
        return obj.job.company
    company.short_description = 'Company'
