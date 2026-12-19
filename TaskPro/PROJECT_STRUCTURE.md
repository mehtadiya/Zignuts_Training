# TaskPro Project Structure

This document explains what every important folder and file in TaskPro does, and how the files work together.

## 1. Folder Tree

```
TaskPro/
├── accounts/                  # App: user registration and "who am I"
│   ├── migrations/            # (empty: this app has no models)
│   ├── __init__.py
│   ├── admin.py               # (empty)
│   ├── apps.py                # App configuration
│   ├── models.py              # (empty: uses Django's built-in User)
│   ├── serializers.py         # RegisterSerializer
│   ├── tests.py               # Tests for register and login
│   ├── urls.py                # /api/auth/... routes
│   └── views.py               # RegisterView, MeView
│
├── config/                    # Project-level configuration
│   ├── __init__.py
│   ├── asgi.py                # ASGI server entry point
│   ├── settings.py            # All project settings
│   ├── urls.py                # Main URL routes
│   └── wsgi.py                # WSGI server entry point
│
├── tasks/                     # App: the task management API
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py    # Creates the tasks_task table
│   ├── __init__.py
│   ├── admin.py               # Registers Task in the admin panel
│   ├── apps.py
│   ├── models.py              # Task model
│   ├── serializers.py         # TaskSerializer (validation)
│   ├── tests.py               # Tests for task CRUD and user isolation
│   ├── urls.py                # /api/tasks/ routes (router)
│   └── views.py               # TaskViewSet
│
├── templates/                 # HTML pages
│   ├── base.html              # Shared layout
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
│
├── static/                    # Front-end assets
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── api.js             # Shared helper functions
│       ├── login.js
│       ├── register.js
│       └── dashboard.js
│
├── .env                       # YOUR secrets (not shared, not in Git)
├── database/
│   └── taskpro_dump.sql       # Sample database (structure + demo data)
├── .env.example               # Template for .env
├── .gitignore                 # Files Git must ignore
├── manage.py                  # Django command-line tool
├── requirements.txt           # Python dependencies
├── README.md
├── INSTALLATION_GUIDE.md
├── PROJECT_STRUCTURE.md       # This file
└── API_DOCUMENTATION.md
```

**Created on your machine but not part of the shared project:** `venv/` (virtual environment), `.env` (your private settings), and `__pycache__/` folders (Python's compiled cache).

## 2. How the Project Is Organised

Django projects are split into **a project** (`config/`) and **apps** (`accounts/`, `tasks/`). Each app does one job:

| Part | Job |
|---|---|
| `config/` | Glue: settings and the top-level URL map. |
| `accounts/` | Registering users and returning the current user. Login and token refresh use ready-made views from simplejwt. |
| `tasks/` | Everything about tasks: the database table, validation, and the API. |
| `templates/` + `static/` | The browser interface. It is plain HTML and JavaScript that calls the API. |
| `database/` | A MySQL dump with the table structure and demo data, for a quick start. |

## 3. The Standard Django Files Explained

These file names appear in each app and always have the same purpose.

| File | Purpose in TaskPro |
|---|---|
| **`models.py`** | Defines database tables as Python classes. `tasks/models.py` defines the `Task` table. `accounts/models.py` is empty because TaskPro uses Django's built-in `User`. |
| **`serializers.py`** | Converts between Python objects and JSON, and **validates incoming data**. `TaskSerializer` checks the title length and due date. `RegisterSerializer` checks the email and password. |
| **`views.py`** | The logic that handles a request and returns a response. `TaskViewSet` provides the whole task CRUD in one class. |
| **`urls.py`** | Maps a URL to a view. Each app has its own `urls.py`, which `config/urls.py` includes. |
| **`admin.py`** | Registers models in the Django admin panel (`/admin/`). Only `Task` is registered. |
| **`apps.py`** | Tells Django the app's name. Rarely edited. |
| **`tests.py`** | Automated tests. Run with `python manage.py test`. |
| **`migrations/`** | Auto-generated files describing database changes. `migrate` runs them to build the tables. |
| **`__init__.py`** | An empty file that marks a folder as a Python package. |

## 4. Important Files in Detail

### `config/settings.py`
The main configuration file. The important parts:
- Loads `.env` with `load_dotenv`, then reads `SECRET_KEY` and the database values with `os.getenv`.
- `DEBUG = True` and `ALLOWED_HOSTS = []` (development mode).
- `INSTALLED_APPS` includes Django's own apps, `rest_framework`, `django_filters`, and TaskPro's `accounts` and `tasks`.
- `TEMPLATES` points to the root `templates/` folder.
- `DATABASES` uses the **MySQL** engine and reads `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` from `.env`.
- `REST_FRAMEWORK`: JWT is the default authentication, and `IsAuthenticated` is the default permission, so every API endpoint requires a login unless it says otherwise.
- `SIMPLE_JWT`: the access token lasts 30 minutes, the refresh token 1 day.
- `TIME_ZONE = 'Asia/Kolkata'`.
- `STATICFILES_DIRS` points to the root `static/` folder.

### `config/urls.py`
The top-level URL map:

| URL | Goes to |
|---|---|
| `admin/` | Django admin |
| `api/auth/` | `accounts/urls.py` |
| `api/` | `tasks/urls.py` |
| `register/`, `login/`, `dashboard/` | Plain HTML pages (rendered with `TemplateView`, with no extra Python code) |
| `` (empty) | Redirects to `/login/` |

### `config/wsgi.py` and `config/asgi.py`
Entry points that web servers use to start the project. `runserver` uses the WSGI one. You normally never edit them.

### `manage.py`
The command-line tool: `runserver`, `migrate`, `createsuperuser`, `test`, and so on.

### `accounts/serializers.py` and `accounts/views.py`
- `RegisterSerializer` accepts `username`, `email` and `password`. The password is write-only (never returned), is checked by Django's password validators, and the email must be unique (case-insensitive). It creates the user with `create_user`, which hashes the password.
- `RegisterView` is open to everyone (`AllowAny`) and creates the user.
- `MeView` returns the logged-in user's `id` and `username`. It requires a valid token.

### `accounts/urls.py`
| URL | View |
|---|---|
| `register/` | `RegisterView` |
| `login/` | simplejwt `TokenObtainPairView` (returns the tokens) |
| `refresh/` | simplejwt `TokenRefreshView` (returns a new access token) |
| `me/` | `MeView` |

### `tasks/models.py`: the `Task` model

| Field | Type | Notes |
|---|---|---|
| `user` | ForeignKey to User | The owner. Deleting a user deletes their tasks (`CASCADE`). |
| `title` | CharField(200) | Required |
| `description` | TextField | Optional |
| `due_date` | DateField | Required |
| `priority` | CharField | `Low`, `Medium` (default) or `High` |
| `status` | CharField | `Pending` (default) or `Completed` |
| `created_at` | DateTimeField | Set automatically |

Tasks are ordered by `due_date` by default.

### `tasks/serializers.py`: `TaskSerializer`
Exposes `id`, `title`, `description`, `due_date`, `priority`, `status`, `created_at`. `id` and `created_at` are read-only. `user` is **not** exposed, so a client can never choose the owner. It validates that the title is at least 3 characters and that the due date is not in the past (only checked when the date is new or changed).

### `tasks/views.py`: `TaskViewSet`
A single class that provides list, create, retrieve, update, partial update and delete.
- `get_queryset` returns only the logged-in user's tasks. This is why a user cannot see or change another user's tasks (those return 404).
- `perform_create` saves the new task with `user=request.user`.
- Filtering by `status` and `priority`, searching by `title`, and ordering by `due_date` are configured here.

### `tasks/urls.py`
Uses a `DefaultRouter`, which automatically creates `/api/tasks/` and `/api/tasks/<id>/` from the viewset.

### `templates/`
- `base.html` is the shared layout: it loads Bootstrap (from a CDN), `style.css`, and `api.js`, and has a message box and two empty blocks (`content`, `scripts`) for each page to fill.
- `login.html`, `register.html` and `dashboard.html` extend `base.html` and add their own form and script. They contain no data. The JavaScript loads the data from the API.

### `static/`
- `css/style.css`: small custom styles (page background, card shapes, message box) on top of Bootstrap.
- `js/api.js`: shared helpers: `showMessage` (alert box), `getErrorText` (formats API errors), `goToLogin` (clears tokens and redirects), and `authFetch` (adds the JWT header and automatically refreshes an expired access token).
- `js/login.js`: sends the login request and stores the tokens in `localStorage`.
- `js/register.js`: sends the registration request.
- `js/dashboard.js`: loads, renders, creates, edits, completes and deletes tasks, and handles search, filters and logout.

## 5. Database Relationship

```
auth_user (Django's built-in User)
   │  id, username, email, password (hashed), ...
   │
   └──< tasks_task            One user has many tasks
          id, user_id (FK), title, description,
          due_date, priority, status, created_at
```

## 6. How the Files Work Together

### Logging in
1. The browser opens `/login/`. `config/urls.py` renders `templates/login.html`, which extends `base.html`.
2. `login.js` sends `POST /api/auth/login/` with the username and password.
3. `config/urls.py` → `accounts/urls.py` → simplejwt's `TokenObtainPairView` checks the user in MySQL and returns `access` and `refresh` tokens, signed with `SECRET_KEY`.
4. `login.js` saves the tokens in `localStorage` and redirects to `/dashboard/`.

### Loading the task list
1. `dashboard.js` calls `authFetch('/api/tasks/?search=...&status=...&priority=...')`.
2. `authFetch` adds the header `Authorization: Bearer <access token>`.
3. `config/urls.py` → `tasks/urls.py` → `TaskViewSet`.
4. `JWTAuthentication` (from `settings.py`) verifies the token and identifies the user. `IsAuthenticated` allows the request.
5. `get_queryset` selects only that user's tasks. The filter backends apply search, filter and ordering.
6. `TaskSerializer` converts the tasks to JSON, and `dashboard.js` draws them on the page.

### Creating a task
1. The dashboard form is sent as `POST /api/tasks/` with JSON.
2. `TaskSerializer` validates the data. If it is invalid, a `400` response with error messages is returned and `dashboard.js` shows them.
3. If it is valid, `perform_create` saves the task with the logged-in user and returns `201`.

### When the access token expires
If an API call returns `401`, `authFetch` calls `/api/auth/refresh/` with the refresh token, stores the new access token, and repeats the original request. If refreshing fails, the user is sent to the login page.

## 7. Files Not in the Shared Project

| Item | Why it is excluded |
|---|---|
| `.env` | Contains private passwords and keys. Each developer creates their own. |
| `venv/` | Machine-specific. Recreate it from `requirements.txt`. |
| `__pycache__/` | Auto-generated Python cache. |
| `db.sqlite3` | Not used. TaskPro uses MySQL. |