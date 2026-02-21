from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .forms import StudentRegistrationForm, ClientRegistrationForm

def register_student(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('users:dashboard')
    else:
        form = StudentRegistrationForm()
    return render(request, 'users/register.html', {'form': form, 'role': 'Student'})

def register_client(request):
    if request.method == 'POST':
        form = ClientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('users:dashboard')
    else:
        form = ClientRegistrationForm()
    return render(request, 'users/register.html', {'form': form, 'role': 'Client'})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('users:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('core:landing')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('users:login')
    
    if request.user.role == 'STUDENT':
        from jobs.models import Application
        applications = Application.objects.filter(student=request.user).order_by('-created_at')
        completed_count = getattr(request.user, 'student_profile', None).trust_score if hasattr(request.user, 'student_profile') else 0 # Just a placeholder
        
        context = {
            'applications': applications,
            'completed_count': applications.filter(job__status='COMPLETED', status='ACCEPTED').count()
        }
        return render(request, 'users/student_dashboard.html', context)
    elif request.user.role == 'CLIENT':
        from jobs.models import Job
        posted_jobs = Job.objects.filter(client=request.user).order_by('-created_at')
        context = {'posted_jobs': posted_jobs}
        return render(request, 'users/client_dashboard.html', context)
    else:
        # Admin Dashboard Query Logic
        from django.contrib.auth import get_user_model
        from jobs.models import Job, Application
        from users.models import StudentProfile
        
        User = get_user_model()
        all_users = User.objects.all().order_by('-date_joined')
        all_jobs = Job.objects.all().order_by('-created_at')
        pending_verifications = StudentProfile.objects.filter(is_verified=False, college_email__isnull=False)

        metrics = {
            'total_users': all_users.count(),
            'total_students': User.objects.filter(role='STUDENT').count(),
            'total_clients': User.objects.filter(role='CLIENT').count(),
            'total_jobs': all_jobs.count(),
            'active_jobs': all_jobs.filter(status='OPEN').count(),
            'completed_jobs': all_jobs.filter(status='COMPLETED').count(),
        }

        context = {
            'metrics': metrics,
            'recent_users': all_users[:10],
            'recent_jobs': all_jobs[:10],
            'pending_verifications': pending_verifications
        }
        return render(request, 'users/admin_dashboard.html', context)

from django.shortcuts import render, redirect
from .forms import UserEditForm, StudentProfileEditForm, ClientProfileEditForm

@login_required
def edit_profile(request):
    if request.user.role == 'STUDENT':
        profile = request.user.student_profile
        user_form = UserEditForm(instance=request.user)
        profile_form = StudentProfileEditForm(instance=profile)
        
        if request.method == 'POST':
            user_form = UserEditForm(request.POST, instance=request.user)
            profile_form = StudentProfileEditForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                return redirect('users:dashboard')

    elif request.user.role == 'CLIENT':
        profile = request.user.client_profile
        user_form = UserEditForm(instance=request.user)
        profile_form = ClientProfileEditForm(instance=profile)
        
        if request.method == 'POST':
            user_form = UserEditForm(request.POST, instance=request.user)
            profile_form = ClientProfileEditForm(request.POST, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                return redirect('users:dashboard')

    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'users/edit_profile.html', context)

