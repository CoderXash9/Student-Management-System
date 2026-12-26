# Student Management System API

A REST API for managing students, courses and course enrollments, built with Django and Django REST Framework.

## Features

- CRUD endpoints for students, courses and enrollments.
- JWT access and refresh token endpoints.
- Authentication required for all three resource APIs.
- Student search, gender filtering and ordering.
- Page-number pagination (5 records per page).
- Serializer validation for student phone numbers, course credits and duplicate enrollments.
- OpenAPI schema and Swagger UI.
- Django admin integration.

> This project currently implements authenticated access, not a multi-role authorization system. Role-specific permissions (for example, admin, faculty and student roles) are a future improvement.

## Technology

| Component | Technology |
|---|---|
| Language | Python 3.11+ |
| Web framework | Django 5.2 |
| REST API | Django REST Framework |
| Authentication | Simple JWT |
| Filtering | django-filter |
| API documentation | drf-spectacular |
| Database | SQLite (development/demo) |
| Static files | WhiteNoise |
| Deployment | Render + Gunicorn |

## API endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET, POST | `/api/students/` | List and create students | JWT |
| GET, PUT, PATCH, DELETE | `/api/students/{id}/` | Retrieve and modify a student | JWT |
| GET, POST | `/api/courses/` | List and create courses | JWT |
| GET, PUT, PATCH, DELETE | `/api/courses/{id}/` | Retrieve and modify a course | JWT |
| GET, POST | `/api/enrollments/` | List and create enrollments | JWT |
| GET, PUT, PATCH, DELETE | `/api/enrollments/{id}/` | Retrieve and modify an enrollment | JWT |
| POST | `/api/token/` | Obtain JWT access and refresh tokens | Public |
| POST | `/api/token/refresh/` | Refresh an access token | Public |
| GET | `/api/schema/` | OpenAPI schema | Public |
| GET | `/api/docs/` | Swagger UI | Public |

The three ModelViewSet resources provide the standard CRUD operations. Search and gender filtering are currently configured on the student resource.

## Authentication

Obtain a token:

```http
POST /api/token/
Content-Type: application/json

{
  "username": "your-username",
  "password": "your-password"
}
```

Use the returned access token on resource requests:

```http
Authorization: Bearer <access-token>
```

Requests to students, courses and enrollments without a valid access token receive an unauthorized response.

## Run locally

### 1. Clone and install

```bash
git clone https://github.com/CoderXash9/Student-Management-System.git
cd Student-Management-System

python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.venv\\Scripts\\Activate.ps1
$env:DJANGO_DEBUG = "true"
```

**macOS / Linux**

```bash
source .venv/bin/activate
export DJANGO_DEBUG=true
```

Install dependencies and initialize the database:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/`.

## Automated tests

Run the Django test suite:

```bash
python manage.py test
```

The suite covers JWT token setup, unauthenticated access to all resources, authenticated student/course/enrollment creation, student phone validation, duplicate email/course/enrollment protection, and student search/filter behavior.

GitHub Actions runs the checks and test suite on pushes and pull requests.

## Deployment configuration

Set these environment variables in the hosting provider:

| Variable | Example |
|---|---|
| `DJANGO_SECRET_KEY` | A new, randomly generated secret |
| `DJANGO_DEBUG` | `false` |
| `DJANGO_ALLOWED_HOSTS` | `your-service.onrender.com` |

Never commit the production secret key. The previous development secret was present in repository source and should be rotated in the hosting environment before deployment of this branch.

The application uses SQLite for this demo. For a multi-user production service, migrate to PostgreSQL and configure persistent storage/backups.

## API documentation

- Swagger UI: `/api/docs/`
- OpenAPI schema: `/api/schema/`

## Repository hygiene

Local virtual environments, SQLite databases, environment files, collected static files and test artifacts are excluded by `.gitignore`. Existing tracked local files must be removed from Git separately after confirming the database contains no needed data.

## Future improvements

- Role-based permissions for administrators, faculty and students.
- PostgreSQL and persistent production storage.
- More complete filtering and ordering for course and enrollment resources.
- Audit logging and object-level permissions.
- Broader API and serializer test coverage.
- CI deployment workflow and monitoring.

## Author

**Ashwini Purohit**  
B.Tech - Computer Science & Engineering (AI & Data Science)

- GitHub: https://github.com/CoderXash9
- LinkedIn: https://linkedin.com/in/ashwinicodes

