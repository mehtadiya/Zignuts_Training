# TaskPro Installation Guide

This guide takes you from a fresh computer to a running TaskPro server. Follow the steps in order. The commands are for **Windows Command Prompt**, with macOS/Linux alternatives where they differ.

## Contents

1. [Requirements](#1-requirements)
2. [Get the project](#2-get-the-project)
3. [Create and activate a virtual environment](#3-create-and-activate-a-virtual-environment)
4. [Install the dependencies](#4-install-the-dependencies)
5. [Configure environment variables](#5-configure-environment-variables)
6. [Set up the MySQL database](#6-set-up-the-mysql-database)
7. [Run the migrations](#7-run-the-migrations)
8. [Create an admin user (optional)](#8-create-an-admin-user-optional)
9. [Run the development server](#9-run-the-development-server)
10. [Check that everything works](#10-check-that-everything-works)
11. [Run the tests (optional)](#11-run-the-tests-optional)
12. [Troubleshooting](#12-troubleshooting)

## 1. Requirements

| Requirement | Version | How to check |
|---|---|---|
| Python | 3.10 – 3.13 (developed on 3.13.0) | `python --version` |
| pip | Any recent version | `pip --version` |
| MySQL Server | 8.0 or newer | In MySQL Workbench run `SELECT VERSION();` |
| Internet | Needed for installing packages and for Bootstrap in the web pages | — |

**Python on Windows:** during installation, tick **"Add python.exe to PATH"**. If `python` is not recognized afterwards, try `py --version`.

**MySQL:** install MySQL Server (and optionally MySQL Workbench), start the server, and make sure you know a MySQL username and password that can create a database.

## 2. Get the project

If you received a ZIP file, extract it. If you use Git:

```
git clone <repository-url>
```

Then open a terminal **inside the project folder**, the one that contains `manage.py`:

```
cd TaskPro
```

(Use your actual folder name if it is different.)

## 3. Create and activate a virtual environment

A virtual environment is a private folder of Python packages for this project only. It keeps TaskPro's packages from clashing with other projects.

**Create it** (do this once):

```
python -m venv venv
```

**Activate it** (do this every time you open a new terminal):

| System | Command |
|---|---|
| Windows Command Prompt | `venv\Scripts\activate` |
| Windows PowerShell | `venv\Scripts\Activate.ps1` |
| macOS / Linux | `source venv/bin/activate` |

When it works, `(venv)` appears at the start of your terminal line.

## 4. Install the dependencies

```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

This installs Django, Django REST Framework, simplejwt, django-filter, mysqlclient, python-dotenv and their dependencies.

> On Linux or macOS, `mysqlclient` needs system libraries first. See [Troubleshooting](#12-troubleshooting).

## 5. Configure environment variables

TaskPro reads its secrets and database settings from a file named `.env` in the project root (the same folder as `manage.py`). This file is private and is **never** shared or committed to Git.

**Create it from the template:**

| System | Command |
|---|---|
| Windows | `copy .env.example .env` |
| macOS / Linux | `cp .env.example .env` |

If `.env.example` is missing, create a new file named exactly `.env` and use the content below.

**Contents of `.env`:**

```
SECRET_KEY='replace-with-your-own-long-random-key'
DB_NAME=taskpro_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

**What each variable does:**

| Variable | Meaning | Example |
|---|---|---|
| `SECRET_KEY` | Django's secret key. It is also used to sign the JWT login tokens. Keep it private. | A long random string |
| `DB_NAME` | Name of the MySQL database TaskPro will use. | `taskpro_db` |
| `DB_USER` | MySQL username. | `root` |
| `DB_PASSWORD` | Password of that MySQL user. | (your own password) |
| `DB_HOST` | Where MySQL is running. | `localhost` |
| `DB_PORT` | MySQL port. | `3306` |

**Generate a SECRET_KEY** (run this after step 4):

```
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the printed text into `.env` between the single quotes: `SECRET_KEY='...'`.

**Rules for the `.env` file:**
- No spaces around the `=` sign.
- The file name is exactly `.env`. On Windows, make sure it is not saved as `.env.txt`.
- Use your own values. Do not use anyone else's password.
- Quote values that contain special characters such as `#` or `$` with single quotes.

## 6. Set up the MySQL database

Django creates **tables**, but it does not create the **database** itself. Create an empty database first, using the same name as `DB_NAME`.

**In MySQL Workbench:** open a connection, open a new SQL tab, run the command below, then click the lightning-bolt button to execute it.

```sql
CREATE DATABASE taskpro_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

- `CHARACTER SET utf8mb4` lets the database store any text, including emoji and all languages.
- If you use a different database name, change `DB_NAME` in `.env` to match.

**Optional: use a dedicated MySQL user instead of `root`** (recommended):

```sql
CREATE USER 'taskpro_user'@'localhost' IDENTIFIED BY 'choose_a_strong_password';
GRANT ALL PRIVILEGES ON taskpro_db.* TO 'taskpro_user'@'localhost';
GRANT ALL PRIVILEGES ON `test\_%`.* TO 'taskpro_user'@'localhost';
FLUSH PRIVILEGES;
```

The second `GRANT` line lets the user create the temporary test database used by `python manage.py test`. Then set `DB_USER=taskpro_user` and the matching `DB_PASSWORD` in `.env`.

## 7. Run the migrations

Migrations create all the tables (Django's built-in tables for users, sessions and admin, plus TaskPro's `tasks_task` table).

> **Want the sample data instead?** Skip this step and follow [Restore the sample database](#alternative-to-step-7-restore-the-sample-database-with-demo-data) below.

```
python manage.py migrate
```

You should see a list of lines ending in `OK`, including `Applying tasks.0001_initial... OK`. If you see an error here, go to [Troubleshooting](#12-troubleshooting).

### Alternative to step 7: restore the sample database (with demo data)

The folder `database/` contains `taskpro_dump.sql`: the full table structure plus demo data (two demo users with 6 tasks, and one admin account). Use it **instead of** step 7 if you want to see the app with data straight away.

**Requirements:** an empty database from step 6, and MySQL 8.0 or newer.

> **Warning:** every table in the dump starts with `DROP TABLE IF EXISTS`. Restoring into a database that already contains TaskPro data **replaces** those tables. Always restore into an empty database.

**Option 1: MySQL Workbench**

1. Menu **Server → Data Import**.
2. Choose **Import from Self-Contained File** and select `database/taskpro_dump.sql`.
3. Under **Default Target Schema**, choose the empty database from step 6.
4. Click **Start Import**.

**Option 2: Command Prompt**

```
mysql -u root -p taskpro_db < database\taskpro_dump.sql
```

Replace `taskpro_db` with your database name. This works in Command Prompt but not in PowerShell. If `mysql` is not recognized, use its full path, for example `"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"`.

**Then confirm the database matches the code:**

```
python manage.py migrate
```

You should see `No migrations to apply.`

**Demo logins** (for local testing only):

| Username | Password | Tasks |
|---|---|---|
| `demo_user` | `TaskProDemo@2026` | 4 |
| `demo_user2` | `TaskProDemo@2026` | 2 |

The dump also contains an admin account named `Diya`, whose password is not provided. To use `/admin/`, create your own admin with `python manage.py createsuperuser` (step 8).


## 8. Create an admin user (optional)

This gives you a login for the Django admin panel at `/admin/`.

```
python manage.py createsuperuser
```

Enter a username, an email (optional) and a password when asked.

## 9. Run the development server

```
python manage.py runserver
```

You should see `Starting development server at http://127.0.0.1:8000/`. Leave this terminal open while you use the app. Press **Ctrl+C** to stop the server.

To use a different port: `python manage.py runserver 8080`.

## 10. Check that everything works

1. Open **http://127.0.0.1:8000/**. You should be redirected to the login page, styled with Bootstrap.
2. Click **Register**, create an account, and you will be sent to the login page.
3. Log in. You should land on the dashboard, titled with your username.
4. Add a task. It should appear in the list.
5. Try **Complete**, **Edit**, **Delete**, the search box, and the status and priority filters.
6. Optional: open **http://127.0.0.1:8000/admin/** and log in with the superuser from step 8.

If all of this works, the installation is complete.

## 11. Run the tests (optional)

```
python manage.py test
```

Django creates a temporary database named `test_` followed by your `DB_NAME`, runs the tests, and deletes it. The MySQL user must be allowed to create databases (see the optional `GRANT` lines in step 6). All tests should pass.

## 12. Troubleshooting

### Python and virtual environment

| Problem | Cause and fix |
|---|---|
| `'python' is not recognized` | Python is not on PATH. Reinstall it with "Add python.exe to PATH" ticked, or use `py` instead of `python`. |
| PowerShell: `running scripts is disabled on this system` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt (`venv\Scripts\activate`) instead. |
| `(venv)` does not appear | The environment is not activated. Run the activation command from step 3 again. |
| `No module named 'django'` (or another package) | The virtual environment is not active, or step 4 was skipped. Activate it and run `pip install -r requirements.txt`. |

### Installing dependencies

| Problem | Cause and fix |
|---|---|
| Error reading `requirements.txt`, or strange characters in package names | The file is not saved as UTF-8 text. Open it in VS Code, click the encoding label in the bottom-right corner, choose **Save with Encoding → UTF-8**, then retry. |
| `mysqlclient` fails to install on Windows (`Microsoft Visual C++ 14.0 or greater is required`) | Run `python -m pip install --upgrade pip` and retry, because newer pip can download a ready-made build. If it still fails, install the Microsoft C++ Build Tools. |
| `mysqlclient` fails on Ubuntu/Debian (`pkg-config`, `mysql_config` not found) | Run `sudo apt install python3-dev default-libmysqlclient-dev build-essential pkg-config`, then retry. |
| `mysqlclient` fails on macOS | Run `brew install mysql pkg-config`, then retry. |

### Environment (`.env`)

| Problem | Cause and fix |
|---|---|
| `ImproperlyConfigured: The SECRET_KEY setting must not be empty` | Django could not read `.env`. Check that the file is in the project root next to `manage.py`, is named exactly `.env` (not `.env.txt`), and contains `SECRET_KEY=...`. |
| Changes to `.env` have no effect | Stop the server (Ctrl+C) and start it again. `.env` is read only at startup. |

### Database

| Problem | Cause and fix |
|---|---|
| `OperationalError (2003) Can't connect to MySQL server` | MySQL is not running or the host/port is wrong. On Windows open **Services**, find **MySQL80** (or similar) and start it. Check `DB_HOST` and `DB_PORT`. |
| `OperationalError (1045) Access denied for user` | Wrong `DB_USER` or `DB_PASSWORD` in `.env`. Check that you can log in to Workbench with the same credentials. |
| `OperationalError (1049) Unknown database 'taskpro_db'` | The database does not exist yet, or `DB_NAME` does not match it. Do step 6. |
| `OperationalError (1044) Access denied ... to database` | The user has no permission on this database. Run the `GRANT` statement from step 6. |
| `Table 'taskpro_db.tasks_task' doesn't exist` | Migrations were not run. Run `python manage.py migrate`. |
| Tests fail with `Access denied` or `Got an error creating the test database` | The MySQL user cannot create databases. Use the optional `GRANT` lines from step 6, or use a user with higher privileges. |

### Running the app

| Problem | Cause and fix |
|---|---|
| `Error: That port is already in use` | Another program uses port 8000. Run `python manage.py runserver 8080` and open `http://127.0.0.1:8080/`. |
| Pages look unstyled (no Bootstrap) | You are offline. Bootstrap is loaded from a CDN, so an internet connection is needed. |
| Dashboard sends you back to the login page | Your login token expired (access token: 30 minutes, refresh token: 1 day) or is missing. Log in again. |
| `DisallowedHost` error when using another address | `ALLOWED_HOSTS` is empty in `config/settings.py`, so the project only supports `localhost` / `127.0.0.1` in development. |