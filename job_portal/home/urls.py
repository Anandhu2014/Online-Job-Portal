from django.urls import path 

from . import views

urlpatterns = [
    
    path('',views.DashboardView.as_view(),name='dashboard'),
    
    path('about/',views.AboutView.as_view(),name='about'),
    
    path('contact/',views.ContactView.as_view(),name='contact'),
    
    path('job_seeker_dashboard/',views.JobSeekerDashboardView.as_view(),name='job_seeker_dashboard'),
    
    path("recruiter_dashboard/",views.RecruiterDashboardView.as_view(),name='recruiter_dashboard'),
    
    path("job_seeker_profile/",views.JobSeekerProfileView.as_view(),name='job_seeker_profile'),
    
    path("job_seeker_edit/",views.JobSeekerEdit.as_view(),name='job_seeker_edit'),
    
    path("recruiter_profile/",views.RecruiterProfileView.as_view(),name='recruiter_profile'),
    
    path("recruiter_edit/",views.RecruiterEdit.as_view(),name='recruiter_edit'),
    
    path("admin_dashboard/",views.AdminDashboardView.as_view(), name="admin_dashboard"),
    
    path("admin_recruiter_list/",views.AdminRecruiterListView.as_view(), name="admin_recruiter_list"),
    
    path("approve_recruiter/<int:pk>/",views.ApproveRecruiterView.as_view(), name="approve_recruiter"),
    
    path("admin_jobseeker_list",views.AdminJobSeekerListView.as_view(), name="admin_jobseeker_list"),
    
    
    
    
]
