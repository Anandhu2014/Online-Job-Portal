from django.shortcuts import render,redirect, get_object_or_404

from django.views import View

from .forms import AddJobForm

from job_portal.utils import send_email

from . models import Job,CategoryChoices, ApplyJob, JobSeekerProfile,StatusChoices,RecruiterProfile

from .forms import ApplyJobForm

from django.contrib import messages

from django.db.models import Q



# Create your views here.


class AddJobView(View):
    
    form_class = AddJobForm
    
    def get(self,request,*args,**kwargs):
        
        form = self.form_class()
        
        data = {'form':form,'title':'Add Job'}
        
        return render(request,'jobs/add-job.html',context=data)
    
    def post(self,request,*args,**kwargs):
        
        form = self.form_class(request.POST,request.FILES)
            
        if form.is_valid():
                
            jobs = form.save(commit=False)
            
            jobs.recruiter = request.user.recruiter_profile
                
            jobs.save()
            
            job_seekers = JobSeekerProfile.objects.filter(
                profile__email__isnull=False
            )

            for js in job_seekers:
                
                send_email(
                    recipient=js.profile.email,
                    template='jobs/email.html',
                    title=f"New Job Posted: {jobs.title}",
                    context={
                        'job': jobs,
                        'jobseeker': js
                    })
            
            messages.success(request, "Job Posted successfully!") 
                
            return redirect('recruiter_dashboard')
              
       
        data = {'form':form,'title':'Add Job'}
        
        return render(request, 'jobs/add-job.html',context=data)
    
    
class JobListView(View):

    def get(self, request, *args, **kwargs):

        recruiter = request.user.recruiter_profile

      
        jobs = Job.objects.filter(recruiter=recruiter,active_status=True).order_by('-created_at')

        search_query = request.GET.get("search", "")
        category_filter = request.GET.get("category", "")

       
        if search_query:
            jobs = jobs.filter(
                Q(title__icontains=search_query) |
                Q(company_name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(location__icontains=search_query)
            )

       
        if category_filter:
            jobs = jobs.filter(category=category_filter)

        data = {
            'title': 'Job List',
            'jobs': jobs,
            'search_query': search_query,
            'category_filter': category_filter,
            'categories': CategoryChoices.choices,
        }

        return render(request, 'jobs/recruiter_job_list.html', context=data)

    
class JobView(View):

    def get(self, request, *args, **kwargs):

        jobs = Job.objects.filter(active_status=True).order_by('-created_at')

        search_query = request.GET.get("search", "")
        category_filter = request.GET.get("category", "")

      
        if search_query:
            jobs = jobs.filter(
                Q(title__icontains=search_query) |
                Q(company_name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(location__icontains=search_query)
            )

       
        if category_filter:
            jobs = jobs.filter(category=category_filter)

        data = {
            "title": "Job List",
            "jobs": jobs,
            "search_query": search_query,
            "category_filter": category_filter,
            "categories": CategoryChoices.choices,
        }

        return render(request, 'jobs/job_list.html', context=data)

    
class DetailsView(View):
    
    def get(self,request,*args,**kwargs):
        
        uuid=kwargs.get('uuid')
        
        job = Job.objects.get(uuid=uuid)
        
        data = {'title':'Job Details','job':job}
        
        return render(request,'jobs/job_details.html',context=data)
    
    
class JobDetailsView(View):
    
    def get(self,request,*args,**kwargs):
        
        uuid=kwargs.get('uuid')
        
        job = Job.objects.get(uuid=uuid)
        
        data = {'title':'Job Details','job':job}
        
        return render(request,'jobs/recruiter_job_details.html',context=data)

class JobEditView(View):
    
    form_class = AddJobForm

    
    def get(self,request,*args,**kwargs):
        
        uuid=kwargs.get('uuid')
        
        job = Job.objects.get(uuid=uuid)
        
        form = self.form_class(instance=job)
        
        data = {'title':'Edit Job','form':form}
        
        return render(request,'jobs/job_edit.html',context=data)
    
    def post(self,request,*args,**kwargs):
        
        uuid=kwargs.get('uuid')
        
        job = Job.objects.get(uuid=uuid)
        
        form = self.form_class(request.POST,request.FILES,instance=job)
            
        if form.is_valid():
            
            form.save()
            
            return redirect('recruiter_job_list')
                
        data = {'form':form,'title':'Edit Job'}
        
        return render(request, 'jobs/job_edit.html',context=data)
    
class JobDeleteView(View):
    
    def get(self,request,*args,**kwargs):
        
        uuid=kwargs.get('uuid')
        
        job = Job.objects.get(uuid=uuid)
        
        job.active_status = False
        
        job.save()
        
        return redirect('recruiter_job_list')   
    
    
class ApplyJobView(View):
    
    def get(self, request, *args, **kwargs):
        
        job_uuid = kwargs.get('uuid')
        
        job = get_object_or_404(Job, uuid=job_uuid)

        job_seeker = get_object_or_404(JobSeekerProfile, profile=request.user)

        # Check if already applied
        already_applied = ApplyJob.objects.filter(job=job, job_seeker=job_seeker, status=StatusChoices.APPLIED).exists()

        if already_applied:
            
            messages.info(request, "You have already applied for this job.")
            
            return redirect('job_details', uuid=job_uuid)

        form = ApplyJobForm()
        
        data = {'form': form, 'job': job,'job_seeker':job_seeker}
        
        return render(request, 'jobs/apply_job.html',context=data )
    

    def post(self, request, *args, **kwargs):
        
        job_uuid = kwargs.get('uuid')
        
        job = get_object_or_404(Job, uuid=job_uuid)

        job_seeker = get_object_or_404(JobSeekerProfile, profile=request.user)
        
        already_applied = ApplyJob.objects.filter(job=job, job_seeker=job_seeker, status=StatusChoices.APPLIED).exists()

        if already_applied:
            
            messages.info(request, "You have already applied for this job.")
            
            return redirect('job_details', uuid=job_uuid)

        form = ApplyJobForm(request.POST, request.FILES)

        if form.is_valid():
            
            apply = form.save(commit=False)
            
            apply.job = job
            
            apply.job_seeker = job_seeker
            
            apply.status = StatusChoices.APPLIED     
            
            apply.save()

            messages.success(request, "Application submitted successfully!")
            
            return redirect('job_details', uuid=job_uuid)
        
        data = {'form': form, 'job': job,'job_seeker':job_seeker}

        return render(request, 'jobs/apply_job.html',context=data)
    
class AppliedJobsView(View):
    
    def get(self, request, *args, **kwargs):

        job_seeker = get_object_or_404(JobSeekerProfile, profile=request.user)

        applied_jobs = ApplyJob.objects.filter(job_seeker=job_seeker,status=StatusChoices.APPLIED).select_related('job')
        
        search_query = request.GET.get("search", "")
        
        category_filter = request.GET.get("category", "")

        if search_query:
            applied_jobs = applied_jobs.filter(
                Q(job__title__icontains=search_query) |
                Q(job__company_name__icontains=search_query) |
                Q(job__description__icontains=search_query) |
                Q(job__location__icontains=search_query)
            )

        
        if category_filter:
            
            applied_jobs = applied_jobs.filter(job__category=category_filter)

        data = {
            "applied_jobs": applied_jobs,
            "search_query": search_query,
            "category_filter": category_filter,
            "categories": CategoryChoices.choices

        }

        

        return render(request, "jobs/applied_jobs.html", context=data)
    


# @login_required
class ApplicantsList(View):
    
    def get(self, request, *args, **kwargs):
       
        recruiter_profile = request.user.recruiter_profile
    
        jobs_posted = Job.objects.filter(recruiter=recruiter_profile)

        applicants = ApplyJob.objects.filter(job__in=jobs_posted).order_by('-applied_at')

        context = {'applicants': applicants}
        
        return render(request, 'jobs/applicants.html', context)
    
 


class AdminJobsView(View):
    def get(self, request):

        
        jobs = Job.objects.all().order_by("-created_at")

        search_query = request.GET.get("search", "")
        
        category_filter = request.GET.get("category", "")
        
        status_filter = request.GET.get("status", "")   

        
        if search_query:
            
            jobs = jobs.filter(
                Q(title__icontains=search_query) |
                Q(company_name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(location__icontains=search_query)
            )

        
        if category_filter:
            jobs = jobs.filter(category=category_filter)

        
        if status_filter == "active":
            
            jobs = jobs.filter(active_status=True)
            
        elif status_filter == "inactive":
            
            jobs = jobs.filter(active_status=False)

        context = {
            
            "jobs": jobs,
            "categories": CategoryChoices.choices,   
            "search_query": search_query,
            "category_filter": category_filter,
            "status_filter": status_filter,
        }

        return render(request, "jobs/admin_job_list.html", context)

