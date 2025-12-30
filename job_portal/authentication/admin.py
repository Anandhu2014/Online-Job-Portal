from django.contrib import admin

from . import models

# Register your models here.

admin.site.register(models.Profile)
admin.site.register(models.RecruiterProfile)
admin.site.register(models.JobSeekerProfile)