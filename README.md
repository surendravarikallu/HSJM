# Hyperlocal Student Microjob Marketplace (StudentConnect)

## Overview
StudentConnect is a robust, hyperlocal microjob marketplace designed to connect verified college students with local community members (clients) who need help with short-term, gig-based tasks. The platform facilitates trust, skill-building, and community engagement.

## Features

### Role-Based Access Control
- **Students**: Verified users with `.edu` or college email addresses who can browse and apply for microjobs. They build their profiles with skills, portfolios, and earn a "Trust Score" based on job performance.
- **Clients**: Local community members or businesses looking to outsource small tasks. They can post jobs, manage applications, and review students upon completion.
- **Admins**: Platform managers who oversee user verification, monitor platform metrics, and resolve disputes.

### Core Functionalities
- **Job Workflow**: Clients post jobs with a budget and description. Students browse and apply. Clients review applications, accept the best fit, and manage the job through to completion.
- **Student Verification**: To maintain a trusted environment, students must verify their identity using a valid college email address.
- **Trust Score System**: After a job is completed, clients leave a rating and review. This feeds into the student's overall Trust Score, making them more competitive for future jobs.
- **Responsive Design**: Built using Django templates and Tailwind CSS, the platform features a modern, mobile-responsive, "glassmorphic" SaaS aesthetic.

## Tech Stack
- **Backend**: Python 3, Django 5
- **Frontend**: HTML5, Django Templates, Tailwind CSS (via CDN)
- **Database**: SQLite (default for development), easily migrating to PostgreSQL for production
- **Authentication**: Django's built-in `AbstractUser` with PBKDF2 password hashing.

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd HSJM(PYTHON)
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   *(Assuming a requirements.txt exists; if not, install django)*
   ```bash
   pip install django
   ```

4. **Apply migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Seed the database (Optional but recommended):**
   This script populates the database with test users, profiles, and demo jobs.
   ```bash
   python seed_data.py
   ```
   *Note: Ensure you are in the project root layer where `seed_data.py` is located.*

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
   The application will be available at `http://127.0.0.1:8000/`.

## Important Links
- Landing Page: `/`
- Login: `/login/`
- Registration: `/register/` (Select Client or Student)
- Dashboards: `/dashboard/`

## Project Structure
- `marketplace_project/`: The core Django project settings and root URL configurations.
- `core/`: App handling the landing page and general static views.
- `users/`: App managing the custom `User` model, Role choices, Profiles (Student/Client), and Authentication.
- `jobs/`: App managing the `Job`, `Application`, and `Review` models alongside the core marketplace logic.
- `seed_data.py`: A utility script for rapidly populating the database for testing and demonstration.
