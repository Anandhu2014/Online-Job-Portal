from django.shortcuts import render,redirect

from django.contrib.auth import authenticate,login,logout as django_logout

from .forms import LoginForm,RecruiterRegisterForm,JobSeekerRegisterForm,ChangePasswordForm

from django.contrib import messages

from django.views import View

from django.contrib.auth import update_session_auth_hash


# Create your views here.


class BaseLoginView(View):
    
    form_class = LoginForm
    
    template_name = None 
    
    redirect_url = None 
    
    user_type = None 
    

    def get(self, request, *args, **kwargs):
        
        form = self.form_class()
        
        data = {'form': form}
        
        return render(request, self.template_name, context=data)

    def post(self, request, *args, **kwargs):
        
        form = self.form_class(request.POST)
        
        error = None

        if form.is_valid():
            
            email = form.cleaned_data.get('email')
            
            password = form.cleaned_data.get('password')

            user = authenticate(username=email, password=password)

            if user:
                
                if self.user_type == "recruiter":
                    
                    if hasattr(user, "recruiter_profile"):
                        
                        if not user.recruiter_profile.approved:
                            
                            error = "Your recruiter account is not yet approved by admin."
                            
                            messages.error(request, error)
                            
                            return render(request, self.template_name, {"form": form, "error": error})
                        
                    else:
                        
                            error = "Invalid recruiter account."
                            
                            return render(request, self.template_name, {"form": form, "error": error})
                
                request.session['user_type'] = self.user_type
                
                login(request, user)
                
                messages.success(request, 'Successfully logged in')
                
                return redirect(self.redirect_url)

            error = 'Invalid email or password'

        data = {'form': form, 'error': error}
        
        return render(request, self.template_name, context=data)


class AdminLoginView(BaseLoginView):
    
    template_name = 'authentication/admin_login.html'
    
    redirect_url = 'admin_dashboard'
    
    user_type = 'admin'


class JobSeekerLoginView(BaseLoginView):
    
    template_name = 'authentication/job_seeker_login.html'
    
    redirect_url = 'job_seeker_dashboard'
    
    user_type = 'jobseeker'


class RecruiterLoginView(BaseLoginView):
    
    template_name = 'authentication/recruiter_login.html'
    
    redirect_url = 'recruiter_dashboard'
    
    user_type = 'recruiter'


class JobSeekerRegisterView(View):
    
    form_class = JobSeekerRegisterForm

    def get(self, request, *args, **kwargs):
        
        form = self.form_class()
        
        data =  {'form': form,'title': 'JobSeeker Registration'}
        
        return render(request, 'authentication/job_seeker_registration.html',context=data)

    def post(self, request, *args, **kwargs):
        
        form = JobSeekerRegisterForm(request.POST, request.FILES)

        if form.is_valid():
            
            form.save()
            
            messages.success(request, "Registered successfully! Please log in.")
            
            return redirect("job_seeker_login")
        
        data = {'form': form,'title':'Registration'}

        return render(request,'authentication/job_seeker_registration.html',context=data)
    
    
class RecruiterRegisterView(View):
    
    form_class = RecruiterRegisterForm

    def get(self, request, *args, **kwargs):
        
        form = self.form_class()
        
        data =  {'form': form,'title': 'Recruiter Registration'}
        
        return render(request, 'authentication/recruiter_registration.html',context=data)

    def post(self, request, *args, **kwargs):
        
        form = RecruiterRegisterForm(request.POST, request.FILES)

        if form.is_valid():
            
            form.save()
            
            messages.success(request, "Recruiter registered successfully! Please log in.")
            
            return redirect("recruiter_login")

        data =  {'form': form,'title': 'Recruiter Registration'}
        
        return render(request, 'authentication/recruiter_registration.html',context=data)



class LogoutView(View):
    
    def get(self,request,*args,**kwargs):
        
        user_type = request.session.get('user_type', None)

        request.session.flush()
        
        django_logout(request)

        
        if user_type == 'admin':
            
            return redirect('admin_login')

        elif user_type == 'recruiter':
            
            return redirect('recruiter_login')

        elif user_type == 'jobseeker':
            
            return redirect('job_seeker_login')

        return redirect('job_seeker_login')

    
        

class ChangePasswordView(View):
    
    form_class = ChangePasswordForm

    def get(self, request, *args, **kwargs):
        
        form = self.form_class()
        
        return render(request, "authentication/change_password.html", {"form": form})

    def post(self, request, *args, **kwargs):
        
        form = self.form_class(request.POST)

        if form.is_valid():

            user = request.user

            old_password = form.cleaned_data['old_password']
            
            if not user.check_password(old_password):
                
                form.add_error('old_password', 'Old password is incorrect')
                
                return render(request, "authentication/change_password.html", {"form": form})

          
            new_password = form.cleaned_data['password']
            
            user.set_password(new_password)
            
            user.save()

            
            update_session_auth_hash(request, user)

            messages.success(request, "Password changed successfully!")
            
            if hasattr(user, 'recruiter_profile'):
                
                return redirect("recruiter_dashboard")
            
            elif hasattr(user, 'jobseeker_profile'):
                
                return redirect("job_seeker_dashboard")
            
        return render(request, "authentication/change_password.html", {"form": form})