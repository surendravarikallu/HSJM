from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('post/', views.post_job, name='post_job'),
    path('browse/', views.browse_jobs, name='browse_jobs'),
    path('<int:pk>/', views.job_detail, name='job_detail'),
    path('<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('<int:pk>/manage/', views.manage_job, name='manage_job'),
    path('<int:pk>/complete/', views.complete_job, name='complete_job'),
    path('<int:pk>/review/', views.leave_review, name='leave_review'),
]
