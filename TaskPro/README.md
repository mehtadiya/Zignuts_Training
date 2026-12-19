# TaskPro

TaskPro is a personal task management web application built with **Django** and **Django REST Framework**. Users register, log in with JWT authentication, and manage their own private list of tasks. Each user can only see and change their own tasks.

## Main Features

- User registration with a unique email and password validation.
- Login with JWT authentication (access and refresh tokens).
- Create, view, update, complete and delete tasks (full CRUD).
- Each user sees only their own tasks.
- Search tasks by title.
- Filter tasks by status (Pending / Completed) and priority (Low / Medium / High).
- Tasks are sorted by due date.
- Validation: the title must be at least 3 characters, and the due date cannot be in the past.
- Simple web interface (Login, Register and Dashboard pages) that talks to the REST API.
- Django admin panel for managing users and tasks.

## Technologies Used

| Area | Technology |
|---|---|
| Language | Python 3.13 |
| Backend framework | Django 5.2 |
| REST API | Django REST Framework 3.18 |
| Authentication | JWT using djangorestframework-simplejwt |
| Filtering | django-filter |
| Database | MySQL (via mysqlclient) |
| Configuration | python-dotenv (`.env` file) |
| Frontend | HTML, CSS, JavaScript (Fetch API), Bootstrap 5 (loaded from a CDN) |

## Prerequisites

- **Python 3.10 – 3.13** (developed on Python 3.13.0). Check with `python --version`.
- **MySQL Server 8.0 or newer**, running on your machine. MySQL Workbench is optional but useful.
- **pip** (comes with Python).
- **Git** (optional, only if you clone the project instead of using the ZIP file).
- An internet connection when using the web pages, because Bootstrap is loaded from a CDN.

## Quick Setup

These commands are for Windows Command Prompt. For macOS/Linux, see [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md).

1. **Open the project folder** (the folder that contains `manage.py`):

   ```
   cd TaskPro
   ```

2. **Create a virtual environment:**

   ```
   python -m venv venv
   ```

3. **Activate it:**

   ```
   venv\Scripts\activate
   ```

4. **Install the dependencies:**

   ```
   pip install -r requirements.txt
   ```

5. **Create your `.env` file** by copying the example, then open `.env` and fill in your own values:

   ```
   copy .env.example .env
   ```

6. **Create an empty MySQL database** (for example in MySQL Workbench). The name must match `DB_NAME` in your `.env`:

   ```sql
   CREATE DATABASE taskpro_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

7. **Create the tables:**

   ```
   python manage.py migrate
   ```

      > **Want sample data?** Instead of this step, restore `database/taskpro_dump.sql` (see [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)), then run `python manage.py migrate`.


8. **(Optional) Create an admin user** for `/admin/`:

   ```
   python manage.py createsuperuser
   ```

9. **Start the development server:**

   ```
   python manage.py runserver
   ```

Now open **http://127.0.0.1:8000/** in your browser. It redirects to the login page. Click **Register** to create your first account.

## Sample Data and Demo Logins

The folder `database/` contains `taskpro_dump.sql`, a MySQL dump with demo data. Restoring it (see [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)) gives you two ready-made users:

| Username | Password | Tasks |
|---|---|---|
| `demo_user` | `TaskProDemo@2026` | 4 |
| `demo_user2` | `TaskProDemo@2026` | 2 |

These credentials are for local testing only. To use the admin panel at `/admin/`, create your own admin with `python manage.py createsuperuser`.

## Running the Tests

```
python manage.py test
```

The MySQL user in your `.env` needs permission to create databases, because Django creates a temporary test database (named `test_` followed by your database name).

## Documentation

| File | What it covers |
|---|---|
| [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) | Detailed setup, database setup and troubleshooting |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | What every folder and file does |
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | All API endpoints with request and response examples |
| [.env.example](.env.example) | Template for the required environment variables |

## Project Structure (Overview)

```
TaskPro/
├── accounts/        # Registration and "current user" API
├── config/          # Project settings and main URL routes
├── database/        # Sample database dump (taskpro_dump.sql)
├── tasks/           # Task model, serializer, API views and tests
├── templates/       # HTML pages (login, register, dashboard)
├── static/          # CSS and JavaScript files
├── manage.py        # Django command-line tool
├── requirements.txt # Python dependencies
└── .env.example     # Template for environment variables
```

## Pages and Main URLs

| URL | Purpose |
|---|---|
| `/` | Redirects to the login page |
| `/register/` | Registration page |
| `/login/` | Login page |
| `/dashboard/` | Task dashboard (requires login) |
| `/api/` | REST API (see API_DOCUMENTATION.md) |
| `/admin/` | Django admin panel |

## Known Limitations

- This project is set up for **local development**: `DEBUG = True` and `ALLOWED_HOSTS` is empty in `config/settings.py`. These must be changed before any production deployment.
- Logout only removes the tokens from the browser. The tokens themselves stay valid until they expire (access token: 30 minutes, refresh token: 1 day).