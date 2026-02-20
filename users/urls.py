from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register/student/', views.register_student, name='register_student'),
    path('register/client/', views.register_client, name='register_client'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]
