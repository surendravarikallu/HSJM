import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'marketplace_project.settings')
django.setup()

from users.models import User
from jobs.models import Job

# Create sample users
admin, _ = User.objects.get_or_create(username='admin', defaults={'email': 'admin@test.com', 'role': 'ADMIN'})
if _: admin.set_password('password123'); admin.save()

client1, _ = User.objects.get_or_create(username='client1', defaults={'email': 'client@test.com', 'role': 'CLIENT', 'first_name': 'John', 'last_name': 'Doe'})
if _: client1.set_password('password123'); client1.save()

student1, _ = User.objects.get_or_create(username='student1', defaults={'email': 'student@university.edu', 'role': 'STUDENT', 'first_name': 'Alice', 'last_name': 'Smith'})
if _: student1.set_password('password123'); student1.save()

# Update profiles
client1.client_profile.company_name = "Local Tech Shop"
client1.client_profile.save()

student1.student_profile.skills = "Python, Design, Tutoring"
student1.student_profile.bio = "Computer Science student looking for microjobs."
student1.student_profile.save()

# Create sample jobs
job1, _ = Job.objects.get_or_create(
    title='Need help setting up a local network',
    defaults={
        'description': 'I need a student to help me route some ethernet cables and configure my home router.',
        'budget': 50.00,
        'location': 'Downtown Library Area',
        'client': client1,
        'status': 'OPEN'
    }
)

job2, _ = Job.objects.get_or_create(
    title='Math tutoring for high schooler',
    defaults={
        'description': 'Looking for an engineering or math student to tutor ALgebra twice a week.',
        'budget': 30.00,
        'location': 'Westside Suburbs',
        'client': client1,
        'status': 'OPEN'
    }
)

print("Sample data seeded successfully!")
