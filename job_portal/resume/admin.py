from django.contrib import admin

from .models import Resume, UserResumePDF


@admin.register(UserResumePDF)
class UserResumePDFAdmin(admin.ModelAdmin):
    list_display = ('user', 'uploaded_at')


admin.site.register(Resume)
