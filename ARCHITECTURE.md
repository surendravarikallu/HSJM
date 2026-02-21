# Application Architecture & Data Flow

## 1. High-Level Architecture Overview

**StudentConnect** follows the standard Django Model-View-Template (MVT) architecture. It is a monolithic web application built primarily with server-side rendered HTML using Tailwind CSS for rapid, modern UI styling.

- **Models**: Defines the single source of truth for the database schema (SQLite).
- **Views**: Contains the business logic, processing requests, querying models, and orchestrating the rendering of templates.
- **Templates**: Presents the UI to the user, consuming context variables passed by the views.

## 2. Core Modules (Apps)

### A. `users` App
Manages everything related to identity.
- Uses a custom `User` model inheriting from Django's `AbstractUser`, adding a `role` field (`STUDENT`, `CLIENT`, `ADMIN`).
- One-to-One relationships extend the User model with `StudentProfile` (handling skills, trust score, college email verification) and `ClientProfile` (handling company names, contact info).

### B. `jobs` App
Manages the lifecycle of a microjob.
- `Job` model: Linked via Foreign Key to a Client. Tracks status (`OPEN`, `IN_PROGRESS`, `COMPLETED`, `CANCELLED`).
- `Application` model: Acts as the intermediary junction between a `Job` and a `Student`. Tracks application status (`PENDING`, `ACCEPTED`, `REJECTED`).
- `Review` model: Created upon job completion, tied to the Job and the Student, contributing to the Trust Score.

### C. `core` App
Handles non-authenticated, general-purpose views like the Landing Page (`/`).

## 3. System Architecture Diagram

Below is the Component/Deployment architecture showing how the system interacts.

```mermaid
flowchart TD
    %% User Layer
    subgraph UserLayer [User Layer]
        Browser([Web Browser])
    end

    %% Application Layer
    subgraph AppLayer [Application Layer - Django]
        Static[Static Files\nTailwind CSS]
        WSGI{Django WSGI Server}
        Auth[Auth/Users App]
        Jobs[Jobs App]
    end

    %% Data Layer
    subgraph DataLayer [Data Layer]
        DB[(SQLite Database)]
    end

    %% Connections
    Browser -->|Requests CSS/JS| Static
    Browser -.->|HTTP GET/POST| WSGI
    
    WSGI -->|Routing/Middleware| Auth
    WSGI -->|Routing/Middleware| Jobs
    
    Auth <-->|Read/Write User Data| DB
    Jobs <-->|Read/Write Job Data| DB
```

## 4. Entity-Relationship (UML) Diagram

Below is the Class diagram representing the SQLite data models and their foreign key relationships.

```mermaid
erDiagram
    User ||--o| StudentProfile : "has (1:1)"
    User ||--o| ClientProfile : "has (1:1)"
    User {
        int id PK
        string username
        string email
        string password
        string role "STUDENT, CLIENT, ADMIN"
    }
    
    StudentProfile {
        int id PK
        int user_id FK
        string college_email
        boolean is_verified
        string skills
        string portfolio_url
        float trust_score
    }
    
    ClientProfile {
        int id PK
        int user_id FK
        string company_name
        string phone_number
    }

    User ||--o{ Job : "posts (as Client)"
    Job {
        int id PK
        int client_id FK
        string title
        text description
        decimal budget
        string location
        string status "OPEN, IN_PROGRESS, COMPLETED, CANCELLED"
        datetime created_at
    }

    User ||--o{ Application : "applies (as Student)"
    Job ||--o{ Application : "receives"
    Application {
        int id PK
        int job_id FK
        int student_id FK
        text message
        string status "PENDING, ACCEPTED, REJECTED"
        datetime created_at
    }

    User ||--o{ Review : "writes (as Client)"
    User ||--o{ Review : "receives (as Student)"
    Job ||--o| Review : "has"
    Review {
        int id PK
        int job_id FK
        int reviewer_id FK
        int target_user_id FK
        int rating "1-5"
        text comment
        datetime created_at
    }
```

## 5. Workflow Flowchart

Below is a Mermaid diagram detailing the core user journey from registration through to job completion.

```mermaid
flowchart TD
    %% Roles
    User([Platform Visitor])
    Student([Student])
    Client([Client])
    Admin([Administrator])

    %% Landing and Auth
    User -->|Visits| LandingPage[Landing Page]
    LandingPage -->|Clicks Sign Up| Registration{Select Role}
    
    %% Registration Paths
    Registration -->|Student| RegisterStudent[Register as Student]
    Registration -->|Client| RegisterClient[Register as Client]
    
    %% Setup Profiles
    RegisterStudent --> ProvideEduEmail[Provide .edu Email & Skills]
    RegisterClient --> ProvideBizInfo[Provide Contact/Biz Info]

    %% Authentication
    ProvideEduEmail --> VerifyEmail{Is Verified?}
    VerifyEmail -->|No| PendingAdmin[Pending Admin Approval]
    VerifyEmail -->|Yes| Login[Login]
    ProvideBizInfo --> Login
    PendingAdmin --> Admin
    Admin -->|Approves| Login

    %% Dashboards
    Login --> RoleCheck{Role Check}
    RoleCheck -->|STUDENT| StudentDash[Student Dashboard]
    RoleCheck -->|CLIENT| ClientDash[Client Dashboard]

    %% Core Workflows - Job Posting
    ClientDash --> PostJob[Post a Microjob]
    PostJob --> JobDatabase[(Job Board)]

    %% Core Workflows - Applying
    StudentDash --> BrowseJobs[Browse Open Jobs]
    BrowseJobs --> JobDatabase
    JobDatabase --> ViewJob[View Job Details]
    ViewJob --> Apply[Submit Application]
    
    %% Workflow - Reviewing Applicants
    Apply --> ClientInbox[Client Views Applicants]
    ClientDash --> ClientInbox
    ClientInbox --> AcceptSelect{Accept Applicant?}
    AcceptSelect -->|Reject| NotifyStudentRejected[Mark as Rejected]
    AcceptSelect -->|Accept| JobInProgress[Mark Job as 'IN_PROGRESS']

    %% Workflow - Completion & Review
    JobInProgress --> WorkPhase[Student Completes Work]
    WorkPhase --> ClientMarksComplete[Client Marks 'COMPLETED']
    ClientMarksComplete --> ReviewPrompt[Leave Review & Rating]
    ReviewPrompt --> UpdateTrustScore[Calculate New Trust Score]
    UpdateTrustScore --> EndJob((Job Finished))
```

## 4. Security & Permissions
- Authentication relies on Django's session framework.
- Decorators (`@login_required`) and custom role-checking functions ensure that route access is strictly enforced. For instance, a Client cannot access `jobs:apply_job`, and a Student cannot access `jobs:post_job`.
- Passwords are automatically hashed via PBKDF2 algorithm with a SHA256 hash.

## 5. UI/UX Paradigm
- Fully responsive across Desktop, Tablet, and Mobile.
- "Glassmorphism" login panels, gradient accents to align with modern SaaS aesthetic.
- Extensive use of dynamic Django Template conditionals to toggle views (e.g. Navigation bar changing based on `user.is_authenticated` and `user.role`).
