from django.db import models

from django.contrib.auth.models import User

from authentication.models import JobSeekerProfile,BaseClass,RecruiterProfile  

from django.utils import timezone



# Create your models here.


# Create your models here.



class JobTypeChoices(models.TextChoices):
    
    FULL_TIME='Full Time', 'Full Time'
    
    PART_TIME='Part Time', 'Part Time'
    
    INTERNSHIP='Internship', 'Internship'
    
    REMOTE='Remote', 'Remote'
    
    HYBRID='Hybrid', 'Hybrid'
    
class CategoryChoices(models.TextChoices):
    
    IT_FIELD='IT Field', 'IT Field'
    
    FINANCE='Finance', 'Finance'
    
    MARKETING='marketing', 'Marketing'
    
    DESIGN='design', 'Design'
    
    SALES='sales', 'Sales'
    
    
class Job(BaseClass):
    
    recruiter = models.ForeignKey(RecruiterProfile,on_delete=models.CASCADE,related_name='jobs')

    title = models.CharField(max_length=200)
    
    company_name = models.CharField(max_length=200)
    
    company_logo = models.ImageField(upload_to='company_logo', blank=True, null=True)
    
    description = models.TextField()
    
    requirements = models.TextField()

    location = models.CharField(max_length=200)
    
    salary = models.CharField(max_length=100, blank=True)

    job_type = models.CharField(max_length=25,choices=JobTypeChoices.choices)
    
    category = models.CharField(max_length=20, choices=CategoryChoices.choices)

    experience_required = models.CharField(max_length=100, blank=True)

    posted_at = models.DateTimeField(auto_now_add=True)
    
    deadline = models.DateField(null=True, blank=True)
    
    website_link = models.URLField(max_length=300, blank=True, null=True)
    
    contact_email = models.EmailField(max_length=200, blank=True, null=True)

    
    class Meta:
        
        verbose_name = 'Jobs'
        
        verbose_name_plural = 'Jobs'

    
    def __str__(self):
        
        return self.title


   
class StatusChoices(models.TextChoices):
    
    APPLIED='Applied', 'Applied'
    
    NOT_APPLIED = 'Not Applied','Not Applied'
    


class ApplyJob(BaseClass):

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    
    job_seeker = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE, related_name="applications")

    resume = models.FileField(upload_to="resume/", null=True, blank=True)

    applied_at = models.DateTimeField(default=timezone.now)

    status = models.CharField(max_length=20, choices=StatusChoices.choices,default=StatusChoices.NOT_APPLIED)

    def __str__(self):
        
        return f"{self.job_seeker.full_name} → {self.job.title}"
