from django import forms

from .models import Job,JobTypeChoices,CategoryChoices

from .models import ApplyJob

class AddJobForm(forms.ModelForm):
    
    class Meta:
        
        model = Job
        
        exclude = ['active_status','created_at', 'modified_at', 'posted_at','recruiter']
        
        widgets = { 
                    'title' : forms.TextInput(attrs={'class':'form-control'}),
                    
                    'company_name' : forms.TextInput(attrs={'class':'form-control'}),
                    
                    'company_logo' : forms.FileInput(attrs={'class':'form-control'}),
                    
                    'description': forms.Textarea(attrs={'class':'form-control','placeholder':'Message'}),
                    
                    'requirements': forms.Textarea(attrs={'class':'form-control','placeholder':'Message'}),
                    
                    'location' : forms.TextInput(attrs={'class':'form-control'}),
                    
                    'salary' : forms.TextInput(attrs={'class':'form-control'}),
                    
                    'experience_required' : forms.TextInput(attrs={'class':'form-control'}),
                    
                    'deadline' : forms.DateInput(attrs={'class':'form-control','type':'date'}),
                    
                    'website_link': forms.URLInput(attrs={'class': 'form-control','placeholder': 'https://example.com'}),

                    'contact_email': forms.EmailInput(attrs={'class': 'form-control','placeholder': 'company@example.com'}),
            
        }
        
    job_type= forms.ChoiceField(choices=JobTypeChoices.choices,widget=forms.Select(attrs={'class':'form-select'}))
    
    category = forms.ChoiceField(choices=CategoryChoices.choices,widget=forms.Select(attrs={'class':'form-select'}))  
    
    
    def clean(self):
        
        cleaned_data = super().clean()
        
        contact_email = cleaned_data.get('contact_email')
        
        website_link =  cleaned_data.get('website_link')
        
        if contact_email:
        
            username,domain =contact_email.split('@')
            
            domain_list= ["gmail.com","yahoo.com","outlook.com","hotmail.com","icloud.com","aol.com","protonmail.com","zoho.com","yandex.com","mail.com","mailinator.com"]
            
            if domain not in domain_list:
                
                self.add_error('contact_email','invalid email address')
            
        if website_link:
       
            if not (website_link.startswith("http://") or website_link.startswith("https://")):
                
                self.add_error('website_link', 'Website link must start with http:// or https://')





class ApplyJobForm(forms.ModelForm):

    class Meta:
        
        model = ApplyJob
        
        fields = ["resume"]

        widgets = {
            "resume": forms.FileInput(attrs={"class": "form-control"}),
           
        }
