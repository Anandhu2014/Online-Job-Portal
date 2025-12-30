from django.shortcuts import render,redirect, get_object_or_404

from django.views import View

from jobs.models import Job,CategoryChoices,ApplyJob

from django.db.models import Q

from job_portal.utils import send_email

from django.contrib.auth.decorators import login_required

from django.utils.decorators import method_decorator

from authentication.permissions import permitted_users


from django.contrib import messages

from authentication.models import JobSeekerProfile,RecruiterProfile

from authentication.forms import JobSeekerProfileForm,RecruiterProfileForm

# from django.contrib.auth.decorators import login_required

# Create your views here.

class DashboardView(View):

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
            'page':'dashboard',
            "title": "dashboard",
            "jobs": jobs,
            "search_query": search_query,
            "category_filter": category_filter,
            "categories": CategoryChoices.choices,
        }

        return render(request, "home/dashboard.html", context=data)

    
class AboutView(View):
    
    def get(self,request,*args,**kwargs):
        
        data = {'page':'about',"title": "about"}

        return render(request,'home/about.html',context=data)

class ContactView(View):
    
    def get(self,request,*args,**kwargs):
        
        data = {'page':'contact',"title": "contact"}

        return render(request,'home/contact.html',context=data)
    

@method_decorator(permitted_users('Job Seeker'),name='dispatch') 
class JobSeekerDashboardView(View):

    def get(self, request, *args, **kwargs):

        job_seeker = request.user.jobseeker_profile

      
        applied_jobs = ApplyJob.objects.filter(
            job_seeker=job_seeker
        ).select_related('job').order_by('-applied_at')

        applied_count = applied_jobs.count()


        data = {
            "page":"dashboard",
            "title": "Job Seeker Dashboard",
            "job_seeker": job_seeker,
            "applied_jobs": applied_jobs[:5],   
            "applied_count": applied_count
            
        }

        return render(request, "home/job_seeker_dashboard.html", context=data)



class RecruiterDashboardView(View):

    def get(self, request, *args, **kwargs):

        recruiter = request.user.recruiter_profile  

       
        job_list = Job.objects.filter(
            recruiter=recruiter,
            active_status=True
        ).order_by('-created_at')

       
        total_jobs = job_list.count()

        total_applicants = ApplyJob.objects.filter(
            job__recruiter=recruiter
        ).count()

       
        recent_applicants = ApplyJob.objects.filter(job__recruiter=recruiter).select_related('job', 'job_seeker').order_by('-applied_at')[:5]

        data = {
            'page':'dashboard',
            "title": "Recruiter Dashboard",
            "recruiter": recruiter,
            "job_list": job_list,
            "total_jobs": total_jobs,
            "total_applicants": total_applicants,
            "recent_applicants": recent_applicants,
        }

        return render(request, "home/recruiter_dashboard.html", context=data)



@method_decorator(permitted_users('Job Seeker'),name='dispatch') 
class JobSeekerProfileView(View):
    
    def get(self,request,*args,**kwargs):
        
        profile = request.user.jobseeker_profile
        
        data = {'jobseeker': profile}
        
        return render(request, 'home/job_seeker_profile.html', context=data)

@method_decorator(permitted_users('Job Seeker'),name='dispatch') 
class JobSeekerEdit(View):
    
    form_class = JobSeekerProfileForm
    
    def get(self,request,*args,**kwargs):
        
        profile = request.user.jobseeker_profile
    
        form = self.form_class(instance=profile)
        
        data = {'title':'Edit profile','form':form}
        
        return render(request, 'home/job_seeker_edit.html',context=data)
    
    def post(self,request,*args,**kwargs):
        
        profile = request.user.jobseeker_profile
            
        form = JobSeekerProfileForm(request.POST, request.FILES, instance=profile)
            
        if form.is_valid():
                
            form.save()
                
            messages.success(request, "Profile updated successfully!")
                
            return redirect('job_seeker_profile')  
        
        data = {'title':'Edit profile','form':form}
        

        return render(request, 'home/job_seeker_edit.html',context=data)
        

class RecruiterProfileView(View):

    def get(self, request, *args, **kwargs):

        profile = request.user.recruiter_profile  # one-to-one relation

        data = {'title':'Recuiter profile','recruiter': profile}

        return render(request, 'home/recruiter_profile.html', context=data)

@method_decorator(permitted_users('Recruiter'),name='dispatch') 
class RecruiterEdit(View):

    form_class = RecruiterProfileForm

    def get(self, request, *args, **kwargs):

        profile = request.user.recruiter_profile
        form = self.form_class(instance=profile)

        data = {'title': 'Edit Profile', 'form': form}

        return render(request, 'home/recruiter_edit.html', context=data)

    def post(self, request, *args, **kwargs):

        profile = request.user.recruiter_profile
        
        form = RecruiterProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('recruiter_profile')

        data = {'title': 'Edit Profile', 'form': form}

        return render(request, 'home/recruiter_edit.html', context=data)
    
    
@method_decorator(permitted_users('Admin'),name='dispatch') 
class AdminDashboardView(View):
    
    def get(self, request, *args, **kwargs):

        recruiter_count = RecruiterProfile.objects.count()
        
        pending_recruiters = RecruiterProfile.objects.filter(approved=False).count()
        
        jobseeker_count = JobSeekerProfile.objects.count()

        job_count = Job.objects.count()
        
        active_jobs = Job.objects.filter(active_status=True).count()
        
        inactive_jobs = Job.objects.filter(active_status=False).count()

        data = {
            "recruiter_count": recruiter_count,
            "pending_recruiters": pending_recruiters,
            "jobseeker_count": jobseeker_count,
            "job_count": job_count,
            "active_jobs": active_jobs,
            "inactive_jobs": inactive_jobs,
        }

        return render(request, "home/admin_dashboard.html", context=data)


@method_decorator(permitted_users('Admin'),name='dispatch') 
class AdminRecruiterListView(View):

    def get(self, request):

        search_query = request.GET.get("search", "")

        recruiters = RecruiterProfile.objects.all().order_by("-created_at")

        if search_query:
            
            recruiters = recruiters.filter(
                Q(company_name__icontains=search_query) |
                Q(recruiter_name__icontains=search_query) |
                Q(phone__icontains=search_query)
            )

        context = {
            "recruiters": recruiters,
            "search_query": search_query,
            "title": "Recruiter List"
        }
        return render(request, "home/admin_recruiter_list.html", context)

@method_decorator(permitted_users('Admin'),name='dispatch') 
class ApproveRecruiterView(View):

    def get(self, request, pk):

        recruiter = get_object_or_404(RecruiterProfile, pk=pk)
        
        recruiter.approved = True
        
        recruiter.save()
        
        send_email(
            recipient=recruiter.profile.email,
            template='home/approve_email.html',
            title="Your Recruiter Account is Approved",
            context={'recruiter': recruiter,}
            )


        return redirect("admin_recruiter_list")
    
@method_decorator(permitted_users('Admin'),name='dispatch') 
class AdminJobSeekerListView(View):

    def get(self, request, *args, **kwargs):
        
        search_query = request.GET.get("search", "")

        jobseekers = JobSeekerProfile.objects.all().order_by("-created_at")

        if search_query:
            
            jobseekers = jobseekers.filter(
                Q(full_name__icontains=search_query) |
                Q(phone__icontains=search_query) |
                Q(skills__icontains=search_query)
            )

        context = {
            "title": "Job Seeker List",
            "jobseekers": jobseekers,
            "search_query": search_query
        }

        return render(request, "home/admin_jobseeker_list.html", context)