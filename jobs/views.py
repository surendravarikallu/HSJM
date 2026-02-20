from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Job
from .forms import JobPostingForm
from django.contrib import messages

@login_required
def post_job(request):
    if request.user.role != 'CLIENT':
        messages.error(request, 'Only clients can post jobs.')
        return redirect('users:dashboard')

    if request.method == 'POST':
        form = JobPostingForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.client = request.user
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('users:dashboard')
    else:
        form = JobPostingForm()
    
    return render(request, 'jobs/post_job.html', {'form': form})

@login_required
def browse_jobs(request):
    jobs = Job.objects.filter(status='OPEN').order_by('-created_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

@login_required
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    has_applied = False
    if request.user.role == 'STUDENT':
        from .models import Application
        has_applied = Application.objects.filter(job=job, student=request.user).exists()
    
    return render(request, 'jobs/job_detail.html', {'job': job, 'has_applied': has_applied})

@login_required
def apply_job(request, pk):
    if request.user.role != 'STUDENT':
        messages.error(request, 'Only students can apply for jobs.')
        return redirect('jobs:job_detail', pk=pk)
        
    job = get_object_or_404(Job, pk=pk)
    from .models import Application
    
    if request.method == 'POST':
        message = request.POST.get('message', '')
        if Application.objects.filter(job=job, student=request.user).exists():
            messages.error(request, 'You have already applied to this job.')
        else:
            Application.objects.create(job=job, student=request.user, message=message)
            messages.success(request, 'Successfully applied for the job!')
        return redirect('users:dashboard')
        
    return render(request, 'jobs/apply_job.html', {'job': job})

@login_required
def manage_job(request, pk):
    job = get_object_or_404(Job, pk=pk, client=request.user)
    applications = job.applications.all()
    
    if request.method == 'POST':
        app_id = request.POST.get('application_id')
        action = request.POST.get('action')
        
        if app_id and action:
            from .models import Application
            application = get_object_or_404(Application, id=app_id, job=job)
            
            if action == 'accept':
                # Reject all other pending applications
                job.applications.filter(status='PENDING').exclude(id=app_id).update(status='REJECTED')
                application.status = 'ACCEPTED'
                application.save()
                job.status = 'IN_PROGRESS'
                job.save()
                messages.success(request, f'You accepted {application.student.first_name}\'s application!')
            elif action == 'reject':
                application.status = 'REJECTED'
                application.save()
                messages.info(request, f'Application rejected.')
                
            return redirect('jobs:manage_job', pk=job.pk)
            
    return render(request, 'jobs/manage_job.html', {'job': job, 'applications': applications})

@login_required
def complete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, client=request.user)
    
    if request.method == 'POST':
        if job.status == 'IN_PROGRESS':
            job.status = 'COMPLETED'
            job.save()
            messages.success(request, 'Job marked as completed. Please leave a review.')
            return redirect('jobs:leave_review', pk=job.pk)
            
    return redirect('jobs:manage_job', pk=job.pk)

@login_required
def leave_review(request, pk):
    job = get_object_or_404(Job, pk=pk, client=request.user, status='COMPLETED')
    accepted_app = job.applications.filter(status='ACCEPTED').first()
    
    if not accepted_app:
        messages.error(request, 'Cannot review: No accepted student found.')
        return redirect('users:dashboard')
        
    student = accepted_app.student
    from .models import Review
    from .forms import ReviewForm
    
    if hasattr(job, 'review'):
        messages.info(request, 'You have already reviewed this job.')
        return redirect('users:dashboard')
        
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.job = job
            review.reviewer = request.user
            review.reviewee = student
            review.save()
            
            # Update student trust score
            reviews = Review.objects.filter(reviewee=student)
            avg_score = sum(r.rating for r in reviews) / reviews.count()
            student.student_profile.trust_score = round(avg_score, 2)
            student.student_profile.save()
            
            messages.success(request, 'Review submitted successfully!')
            return redirect('users:dashboard')
    else:
        form = ReviewForm()
        
    return render(request, 'jobs/leave_review.html', {'form': form, 'student': student, 'job': job})
