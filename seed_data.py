import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'marketplace_project.settings')
django.setup()

from users.models import User
from jobs.models import Job, Application, Review

print("Flushing database...")
# Delete all users (cascades profiles, jobs, applications, reviews)
User.objects.all().delete()

print("Seeding new realistic data...")

# 1. Admins
admin = User.objects.create_user(username='admin', email='admin@studentconnect.com', password='password123', role='ADMIN', first_name='Super', last_name='Admin')

# 2. Clients
client1 = User.objects.create_user(username='sarah_local', email='sarah.bakery@gmail.com', password='password123', role='CLIENT', first_name='Sarah', last_name='Jenkins')
client1.client_profile.company_name = "Sarah's Sweet Treats"
client1.client_profile.phone_number = "555-0198"
client1.client_profile.save()

client2 = User.objects.create_user(username='mike_tech', email='mike.builder@startup.io', password='password123', role='CLIENT', first_name='Mike', last_name='Ross')
client2.client_profile.company_name = "TechFlow Solutions"
client2.client_profile.phone_number = "555-8821"
client2.client_profile.save()

# 3. Students
student1 = User.objects.create_user(username='josh_dev', email='joshua.m@university.edu', password='password123', role='STUDENT', first_name='Joshua', last_name='Miller')
student1.student_profile.skills = "Python, Web Development, Django, Graphic Design"
student1.student_profile.bio = "Senior Computer Science student. I love building web apps and helping local businesses modernize."
student1.student_profile.is_verified = True
student1.student_profile.save()

student2 = User.objects.create_user(username='emily_tutor', email='em.clark@university.edu', password='password123', role='STUDENT', first_name='Emily', last_name='Clark')
student2.student_profile.skills = "Math, Physics Tutor, English Literature, Data Entry"
student2.student_profile.bio = "Junior Mathematics major. Great with kids and high school students who need help passing exams."
student2.student_profile.is_verified = True
student2.student_profile.save()

student3 = User.objects.create_user(username='mark_media', email='mark.social@university.edu', password='password123', role='STUDENT', first_name='Mark', last_name='Zhan')
student3.student_profile.skills = "Social Media Management, Photography, Video Editing"
student3.student_profile.bio = "Marketing major looking to build my portfolio. I will run your Instagram!"
student3.student_profile.is_verified = False # Pending verification
student3.student_profile.save()


# 4. Jobs
job1 = Job.objects.create(
    client=client1,
    title='Setup Shopify Store for Bakery',
    description='I need a tech-savvy student to help me migrate my bakery menu to a Shopify store and setup local delivery zones. Should take about 5-6 hours total.',
    budget=150.00,
    location='Downtown Bakery (In-person/Hybrid)',
    status='OPEN'
)

job2 = Job.objects.create(
    client=client1,
    title='Chalkboard Menu Design',
    description='Looking for someone with good handwriting and artistic skills to redraw our large outdoor chalkboard menu.',
    budget=40.00,
    location='Downtown Bakery',
    status='OPEN'
)

job3 = Job.objects.create(
    client=client2,
    title='High School Calculus Tutoring',
    description='My son needs help preparing for his AP Calculus exam. Looking for 2 hours a week for the next month.',
    budget=200.00,
    location='Westside Suburbs',
    status='IN_PROGRESS'
)

job4 = Job.objects.create(
    client=client2,
    title='Data Entry - Lead Generation',
    description='Need an organized student to take business cards from a recent conference and put them into an Excel spreadsheet.',
    budget=50.00,
    location='Remote',
    status='COMPLETED'
)

# 5. Applications
app1 = Application.objects.create(
    job=job1,
    student=student1,
    message="Hi Sarah, I've built 3 Shopify stores for local businesses in the past year. I can definitely help you set this up perfectly! Check my portfolio.",
    status='PENDING'
)

app2 = Application.objects.create(
    job=job2,
    student=student3,
    message="I am an amateur artist and I do chalkboard lettering for fun. I'd love to help out!",
    status='PENDING'
)

app3 = Application.objects.create(
    job=job3,
    student=student2,
    message="I'm a Math major with a 4.0 GPA. I tutored AP Calc at my high school for two years. Let's get him an A!",
    status='ACCEPTED'
)

app4 = Application.objects.create(
    job=job4,
    student=student2,
    message="I type 90 WPM and am highly organized. I can knock this out in an afternoon.",
    status='ACCEPTED'
)

# 6. Reviews (For the COMPLETED job)
Review.objects.create(
    job=job4,
    reviewer=client2,
    reviewee=student2,
    rating=5,
    feedback="Emily was incredibly fast and perfectly accurate. Didn't miss a single digit on the phone numbers. Highly recommend!"
)

# Update Trust Score
student2.student_profile.trust_score = 5.00
student2.student_profile.save()


print("Database successfully seeded with realistic profiles, jobs, applications, and reviews. \nLogin with:")
print("- Admin: admin / password123")
print("- Client: sarah_local / password123")
print("- Student: josh_dev / password123")
