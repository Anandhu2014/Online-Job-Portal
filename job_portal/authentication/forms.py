from django import forms

import re

from django.contrib.auth.forms import UserCreationForm

from authentication.models import Profile, RecruiterProfile, UserRoles,JobSeekerProfile

from authentication.models import Profile, RecruiterProfile, UserRoles

from django.contrib.auth.forms import UserCreationForm

from .models import Profile, RecruiterProfile, UserRoles


class RecruiterRegisterForm(UserCreationForm):

    
    company_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    recruiter_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    company_website = forms.URLField(required=False, widget=forms.URLInput(attrs={'class': 'form-control'}))
    
    company_logo = forms.ImageField(required=False, widget=forms.FileInput(attrs={'class': 'form-control'}))

    
    phone = forms.CharField(max_length=15, widget=forms.TextInput(attrs={'class': 'form-control'}))

    class Meta:
        
        model = Profile
        
        fields = ["email", "password1", "password2"]

        widgets = {"email": forms.EmailInput(attrs={'class': 'form-control'})}
        
    def __init__(self, *args, **kwargs):
        
        super().__init__(*args, **kwargs)
        
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
        
    def clean(self):
        
        cleaned_data = super().clean()
        
        cleaned_data["company_logo"] = self.files.get("company_logo")
        
        return cleaned_data
    
    def clean(self):
        
        cleaned_data = super().clean()

        phone = cleaned_data.get('phone')
        
       
        if phone:
            
            if JobSeekerProfile.objects.filter(phone=phone).exists() and not self.instance.pk:
                
                self.add_error('phone', "This phone number already exists.")

            
            pattern = '(\\+91)?\\d{10}'
            
            if not re.fullmatch(pattern, phone):
                
                self.add_error('phone', "Enter a valid phone number.")


    def save(self, commit=True):

        user = super().save(commit=False)
        
        user.role = UserRoles.RECRUITER
        
        user.email = self.cleaned_data['email']
        
        user.username = self.cleaned_data['email']

        if commit:
            
            user.save()

            RecruiterProfile.objects.create(
                profile=user,
                company_name=self.cleaned_data["company_name"],
                recruiter_name=self.cleaned_data["recruiter_name"],
                company_website=self.cleaned_data.get("company_website"),
                company_logo=self.cleaned_data.get("company_logo"),
                phone=self.cleaned_data["phone"]
            )

        return user
    
    


class JobSeekerRegisterForm(UserCreationForm):

    full_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    phone = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))

    class Meta:
        
        model = Profile
        
        fields = ["email", "password1", "password2"]

        widgets = {"email": forms.EmailInput(attrs={'class': 'form-control'})}
        
    def __init__(self, *args, **kwargs):
        
        super().__init__(*args, **kwargs)
        
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
        
    def clean(self):
        
        cleaned_data = super().clean()

        phone = cleaned_data.get('phone')
       
        if phone:
            # check duplicate
            if JobSeekerProfile.objects.filter(phone=phone).exists() and not self.instance.pk:
                
                self.add_error('phone', "This phone number already exists.")

            # check format
            pattern = '(\\+91)?\\d{10}'
            
            if not re.fullmatch(pattern, phone):
                
                self.add_error('phone', "Enter a valid phone number.")

    def save(self, commit=True):

        user = super().save(commit=False)
        
        user.role = UserRoles.JOB_SEEKER
        
        user.email = self.cleaned_data['email']
        
        user.username = self.cleaned_data['email']

        if commit:
            
            user.save()

            JobSeekerProfile.objects.create(
                profile=user,
                full_name=self.cleaned_data["full_name"],
                phone=self.cleaned_data["phone"]
            )

        return user

    
    
class LoginForm(forms.Form):
    
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-control',
                                                            'required':'required'}))
    
    password = forms.CharField(max_length=20,widget=forms.PasswordInput(attrs={'class':'form-control',
                                                                               'required':'required'}))
    
    def clean(self):
        
        cleaned_data = super().clean()
        
        email = cleaned_data.get('email')
            
        if not Profile.objects.filter(username=email):
            
            self.add_error('email','not a registered email address')
            
    

class JobSeekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        fields = ['full_name', 'phone', 'experience', 'skills', 'resume', 'photo']
        
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'experience': forms.TextInput(attrs={'class': 'form-control'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'resume': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class RecruiterProfileForm(forms.ModelForm):
    
    class Meta:
        
        model = RecruiterProfile
        
        fields = [
            'company_name',
            'recruiter_name',
            'company_website',
            'company_logo',
            'phone',
        ]
        
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'recruiter_name': forms.TextInput(attrs={'class': 'form-control'}),
            'company_website': forms.URLInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'company_logo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        
        
class ChangePasswordForm(forms.Form):

    old_password = forms.CharField(max_length=20,widget=forms.PasswordInput(attrs={'class': 'form-control', 'required': 'required'}))

    password = forms.CharField(max_length=20,widget=forms.PasswordInput(attrs={'class':'form-control','required':'required'}))

    confirm_password = forms.CharField(max_length=20,widget=forms.PasswordInput(attrs={'class':'form-control','required':'required'}))
    
    def clean(self):
        
        cleaned_data = super().clean()
        
        password = cleaned_data.get('password')
        
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            
            self.add_error('confirm_password', 'Password mismatch')


