from django.urls import path 

from . import views

urlpatterns = [
    
    path('admin_login/',views.AdminLoginView.as_view(),name='admin_login'),
    path('recruiter_login/',views.RecruiterLoginView.as_view(),name='recruiter_login'),
    path('job_seeker_login/',views.JobSeekerLoginView.as_view(),name='job_seeker_login'),
    path('job_seeker_register/',views.JobSeekerRegisterView.as_view(),name='job_seeker_register'),
    path('recruiter_register/',views.RecruiterRegisterView.as_view(),name='recruiter_register'),
    path('logout/',views.LogoutView.as_view(),name='logout'),
    path('change_password/',views.ChangePasswordView.as_view(),name='change_password'),
    
]