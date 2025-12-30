from django.urls import path 

from . import views

urlpatterns = [
    
    path('add-job/',views.AddJobView.as_view(),name='add-job'),
    
    path('recruiter_job_list/',views.JobListView.as_view(),name='recruiter_job_list'),
    
    path('recruiter_job_details/<str:uuid>/',views.JobDetailsView.as_view(),name='recruiter_job_details'),
    
    path('job_details/<str:uuid>/',views.DetailsView.as_view(),name='job_details'),
    
    path('job_edit/<str:uuid>/',views.JobEditView.as_view(),name='job_edit'),
    
    path('job_delete/<str:uuid>/',views.JobDeleteView.as_view(),name='job_delete'),
    
    path('jobs/',views.JobView.as_view(),name='jobs'),
    
   path('apply_job/<uuid:uuid>/', views.ApplyJobView.as_view(), name='apply_job'),
   
   path('applied_jobs/', views.AppliedJobsView.as_view(), name='applied_jobs'),
   
   path('applicants/', views.ApplicantsList.as_view(), name='applicants'),
   
   path('admin_job_list/', views.AdminJobsView.as_view(), name='admin_job_list'),

    
    
]
