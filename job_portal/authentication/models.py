from django.db import models

import uuid

from django.contrib.auth.models import AbstractUser




class BaseClass(models.Model):
    
    uuid = models.UUIDField(unique=True,default=uuid.uuid4,editable=False)
    
    active_status = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    modified_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        
        abstract = True

class UserRoles(models.TextChoices):
    
    ADMIN = "Admin", "Admin"
    
    RECRUITER = "Recruiter", "Recruiter"
    
    JOB_SEEKER = "Job Seeker", "Job Seeker"


class Profile(AbstractUser):

    role = models.CharField(max_length=20,choices=UserRoles.choices)

    
    class Meta:
        
        verbose_name = 'Profiles'
        
        verbose_name_plural = 'Profiles'

    def __str__(self):
        
        return f"{self.username} ({self.role})"
    
class RecruiterProfile(BaseClass):
    
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE, related_name='recruiter_profile')
    
    company_name = models.CharField(max_length=150)
    
    recruiter_name = models.CharField(max_length=150)
    
    company_website = models.URLField(blank=True, null=True)
    
    company_logo = models.ImageField(upload_to="company_logo/", null=True, blank=True)
    
    phone = models.CharField(max_length=15, blank=True, null=True)
    
    approved = models.BooleanField(default=False)

    def __str__(self):
        
        return self.company_name


class JobSeekerProfile(BaseClass):
    
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE, related_name='jobseeker_profile')
    
    full_name = models.CharField(max_length=255)
    
    photo = models.ImageField(upload_to='photo', blank=True, null=True)
    
    resume = models.FileField(upload_to="resume", null=True, blank=True)
    
    skills = models.TextField(blank=True, null=True)
    
    phone = models.CharField(max_length=15, blank=True, null=True)
    
    experience = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        
        return self.full_name










