from urllib.parse import quote

from django.conf import settings
from django.db import models


class Company(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    website = models.URLField(blank=True, null=True)
    required_skills = models.CharField(max_length=300)
    eligibility = models.CharField(max_length=200, help_text="e.g. CGPA > 7.0")
    package = models.CharField(max_length=100)
    logo = models.URLField(max_length=500, blank=True, null=True, help_text="Direct URL to company logo")

    def __str__(self):
        return self.name

    @property
    def display_logo_url(self):
        """
        Return a usable image URL: stored https/http logo, or a generated monogram
        when no logo is set. Many external logo URLs block hotlinking unless the
        browser omits the Referer header (see templates: referrerpolicy).
        """
        url = (self.logo or "").strip()
        if url.startswith("https://") or url.startswith("http://"):
            return url
        label = (self.name or "Co").strip() or "Co"
        return (
            "https://ui-avatars.com/api/?name="
            f"{quote(label[:50])}&size=128&background=6366f1&color=ffffff&bold=true"
        )

class PreferredCompany(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='preferred_companies')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='preferred_by')

    class Meta:
        unique_together = ('user', 'company')
