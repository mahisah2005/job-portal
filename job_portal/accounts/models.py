from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class CustomUserManager(BaseUserManager):
    def create_user(self, USN, password=None, **extra_fields):
        if not USN:
            raise ValueError('The USN must be set')
        user = self.model(USN=USN, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, USN, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        return self.create_user(USN, password, **extra_fields)

class CustomUser(AbstractUser):
    username = None  # Remove the default username field
    USN = models.CharField(max_length=254, unique=True, verbose_name="USN")
    name = models.CharField(max_length=150)
    email = models.EmailField(blank=True, null=True) # Optional now
    phone = models.CharField(max_length=15, blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    academic_scores = models.TextField(blank=True, null=True, verbose_name="Academic Scores")
    achievements = models.TextField(blank=True, null=True)

    USERNAME_FIELD = 'USN'
    REQUIRED_FIELDS = ['name']

    objects = CustomUserManager()

    def __str__(self):
        return self.USN
