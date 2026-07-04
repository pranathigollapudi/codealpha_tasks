# Job Board Platform Backend

A production-ready REST API backend for a Job Board Platform built with Python, Django, and Django REST Framework (DRF).

## Features

- **Role-Based Authentication**: JWT-based authentication using `djangorestframework-simplejwt`. Users register as either **Employer** or **Candidate**.
- **Profiles**: Separate profile schemas for Employers (`EmployerProfile`) and Candidates (`CandidateProfile`).
- **Resumes**: Candidates can upload PDF/DOC/DOCX resumes (only one active resume allowed per candidate, upload automatically replaces any previous resume).
- **Job Listings**: Employers can post, update, and delete job listings. Includes salary range, employment type, requirements, and deadlines.
- **Job Search & Filters**: Advanced job search with pagination, filtering (keyword, location, salary range, experience, employment type, category, latest jobs), and sorting.
- **Job Applications**: Candidates can apply to active jobs before deadlines. Automatic prevention of duplicate applications.
- **Employer Notifications**: Automatic in-app notification generated for employers when a candidate applies.
- **Reporting Dashboard**: High-level statistical reports on total/active/inactive jobs, employers, candidates, application breakdown by status, and applications per job.
- **Django Admin Customization**: Richly customized Admin dashboard for managing all platform models.
- **Swagger Documentation**: Complete OpenAPI 3.0 documentation using `drf-spectacular`.

---

## Tech Stack

- **Framework**: Django & Django REST Framework
- **Authentication**: JSON Web Token (JWT)
- **Database**: SQLite (default, easily switchable to PostgreSQL)
- **Image Handling & Uploads**: Pillow / Django Media Storage
- **Documentation**: Swagger UI / OpenAPI 3.0 (`drf-spectacular`)

---

## Setup Instructions

### 1. Prerequisites
- Python 3.10+ (Tested on Python 3.14.2)
- `pip` package manager

### 2. Install Dependencies
Clone this repository, navigate to the project directory, and install the required packages:
```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations
Create and apply database tables:
```bash
cd job_board_backend
python manage.py makemigrations
python manage.py migrate
```

### 4. Create an Admin User (Superuser)
Create a superuser to access the Django Admin dashboard:
```bash
python manage.py createsuperuser
```

### 5. Run the Development Server
Start the local server:
```bash
python manage.py runserver
```
The backend will run on `http://127.0.0.1:8000/`.

---

## Running Unit Tests
To run the automated test suite covering all apps, filters, authentication, and permissions:
```bash
python manage.py test
```

---

## API Documentation (Swagger UI)

Once the server is running, you can access the interactive API docs at:
- **Swagger UI**: [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
- **Schema File (YAML)**: [http://127.0.0.1:8000/api/schema/](http://127.0.0.1:8000/api/schema/)

---

## API Endpoints Reference

### Authentication
- `POST /api/register/` - Register a new user (`role` choice: `EMPLOYER` or `CANDIDATE`).
- `POST /api/login/` - Login and obtain access & refresh JWT tokens.
- `POST /api/token/refresh/` - Refresh access token.

### Employer
- `GET /api/employer/profile/` - View current employer profile.
- `POST /api/employer/profile/` - Create employer profile.
- `PUT /api/employer/profile/` - Update employer profile.
- `DELETE /api/employer/profile/` - Delete employer profile.

### Candidate
- `GET /api/candidate/profile/` - View current candidate profile.
- `POST /api/candidate/profile/` - Create candidate profile.
- `PUT /api/candidate/profile/` - Update candidate profile.
- `DELETE /api/candidate/profile/` - Delete candidate profile.

### Resume
- `POST /api/resume/upload/` - Upload resume (supports PDF, DOC, DOCX; replaces old one).
- `GET /api/resume/` - Retrieve candidate's active resume.
- `DELETE /api/resume/` - Delete candidate's resume.

### Jobs
- `POST /api/jobs/` - Create job listing (Employer only).
- `GET /api/jobs/` - List active jobs (or employer's own listings).
- `GET /api/jobs/{id}/` - Retrieve a job listing's details.
- `PUT /api/jobs/{id}/` - Update a job listing (Owner only).
- `DELETE /api/jobs/{id}/` - Delete a job listing (Owner only).
- `GET /api/jobs/search/` - Filter/search jobs (keyword, location, salary range, experience, employment type, category).

### Applications
- `POST /api/jobs/{id}/apply/` - Apply for a job (Candidate only; checks active job, deadline, duplicate, and resume existence).
- `GET /api/applications/` - List applications (Candidates see theirs; Employers see ones for their jobs).
- `GET /api/applications/{id}/` - Retrieve specific application details.
- `PATCH /api/applications/{id}/status/` - Update status of an application (Owner of job listing only).

### Notifications
- `GET /api/notifications/` - List employer notifications.
- `PATCH /api/notifications/{id}/` - Mark notification as read.

### Reports
- `GET /api/reports/dashboard/` - High-level metrics report (Total jobs, active/inactive, user counts, application status breakdown, applications per job).
