# TaskPro API Documentation

TaskPro exposes a JSON REST API built with Django REST Framework. Authentication uses JWT (JSON Web Tokens).

## 1. Overview

| Item | Value |
|---|---|
| Base URL (local) | `http://127.0.0.1:8000` |
| Data format | JSON |
| Authentication | JWT Bearer token |
| Pagination | None. The task list returns a plain JSON array. |
| Date format | `YYYY-MM-DD` (for example `2026-12-25`) |
| Timestamps | ISO 8601 with time zone (project time zone: Asia/Kolkata) |

> **Trailing slash:** every URL ends with `/`. Write `/api/tasks/`, not `/api/tasks`.

## 2. Endpoint Summary

| Method | Endpoint | Auth required | Description |
|---|---|---|---|
| POST | `/api/auth/register/` | No | Create a new account |
| POST | `/api/auth/login/` | No | Log in and get tokens |
| POST | `/api/auth/refresh/` | No | Get a new access token |
| GET | `/api/auth/me/` | Yes | Get the current user |
| GET | `/api/tasks/` | Yes | List your tasks (search, filter, sort) |
| POST | `/api/tasks/` | Yes | Create a task |
| GET | `/api/tasks/<id>/` | Yes | Get one task |
| PUT | `/api/tasks/<id>/` | Yes | Replace a task (full update) |
| PATCH | `/api/tasks/<id>/` | Yes | Change some fields of a task |
| DELETE | `/api/tasks/<id>/` | Yes | Delete a task |

## 3. JWT Authentication

1. **Register** an account (once).
2. **Log in** with your username and password. You receive two tokens:
   - `access`: used to call the API. Valid for **30 minutes**.
   - `refresh`: used only to get a new access token. Valid for **1 day**.
3. **Send the access token** in the `Authorization` header of every protected request.
4. When the access token expires (you get `401`), call **refresh** with your refresh token to get a new access token.
5. When the refresh token expires, log in again.

### Required headers

| Header | Value | When |
|---|---|---|
| `Content-Type` | `application/json` | Every request that sends a body (POST, PUT, PATCH) |
| `Authorization` | `Bearer <access_token>` | Every protected endpoint |

Example: `Authorization: Bearer eyJhbGciOiJIUzI1NiIs...`

## 4. Quick Walkthrough with curl

These commands are for Windows Command Prompt. On macOS/Linux, use single quotes around the JSON instead, for example `-d '{"username":"amit","password":"Sunrise@4821"}'`. In PowerShell, type `curl.exe` instead of `curl`.

**1. Register**

```
curl -X POST http://127.0.0.1:8000/api/auth/register/ -H "Content-Type: application/json" -d "{\"username\":\"amit\",\"email\":\"amit@example.com\",\"password\":\"Sunrise@4821\"}"
```

**2. Log in** (copy the `access` value from the response)

```
curl -X POST http://127.0.0.1:8000/api/auth/login/ -H "Content-Type: application/json" -d "{\"username\":\"amit\",\"password\":\"Sunrise@4821\"}"
```

**3. Create a task** (replace `<access_token>` and use a date that is today or later)

```
curl -X POST http://127.0.0.1:8000/api/tasks/ -H "Content-Type: application/json" -H "Authorization: Bearer <access_token>" -d "{\"title\":\"Study DRF\",\"due_date\":\"2026-12-25\"}"
```

**4. List your tasks**

```
curl http://127.0.0.1:8000/api/tasks/ -H "Authorization: Bearer <access_token>"
```

You can also test with Postman or the Thunder Client extension in VS Code: set the method and URL, add the headers from section 3, and put the JSON in the Body (raw, JSON).

## 5. Authentication Endpoints

### 5.1 Register

`POST /api/auth/register/`: no token needed.

**Request body**

| Field | Type | Required | Rules |
|---|---|---|---|
| `username` | string | Yes | Must be unique |
| `email` | string | Yes | Valid email, must be unique (case-insensitive) |
| `password` | string | Yes | Must pass Django's password validators (at least 8 characters, not too common, not entirely numeric, not too similar to the username) |

```json
{
  "username": "amit",
  "email": "amit@example.com",
  "password": "Sunrise@4821"
}
```

**Success: `201 Created`** (the password is never returned)

```json
{
  "id": 1,
  "username": "amit",
  "email": "amit@example.com"
}
```

**Error: `400 Bad Request`**: duplicate username or email, weak password:

```json
{
  "username": ["A user with that username already exists."],
  "email": ["This email is already registered."],
  "password": [
    "This password is too short. It must contain at least 8 characters.",
    "This password is too common.",
    "This password is entirely numeric."
  ]
}
```

Missing fields:

```json
{
  "username": ["This field is required."],
  "email": ["This field is required."],
  "password": ["This field is required."]
}
```

Invalid email:

```json
{ "email": ["Enter a valid email address."] }
```

### 5.2 Login

`POST /api/auth/login/`: no token needed.

**Request body**

```json
{
  "username": "amit",
  "password": "Sunrise@4821"
}
```

**Success: `200 OK`**

```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIs...",
  "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

**Errors**

Wrong username or password, `401 Unauthorized`:

```json
{ "detail": "No active account found with the given credentials" }
```

Missing fields, `400 Bad Request`:

```json
{
  "username": ["This field is required."],
  "password": ["This field is required."]
}
```

### 5.3 Refresh the access token

`POST /api/auth/refresh/`: no access token needed, but you must send the refresh token.

**Request body**

```json
{ "refresh": "eyJhbGciOiJIUzI1NiIs..." }
```

**Success: `200 OK`**

```json
{ "access": "eyJhbGciOiJIUzI1NiIs..." }
```

Only a new `access` token is returned. The refresh token stays the same until it expires.

**Error: `401 Unauthorized`** (invalid or expired refresh token):

```json
{
  "detail": "Token is invalid",
  "code": "token_not_valid"
}
```

### 5.4 Current user

`GET /api/auth/me/`: requires `Authorization: Bearer <access_token>`.

**Success: `200 OK`**

```json
{
  "id": 1,
  "username": "amit"
}
```

## 6. Task Endpoints

All task endpoints require the `Authorization` header. **Every user sees and changes only their own tasks.**

### The Task object

| Field | Type | Writable | Description |
|---|---|---|---|
| `id` | integer | No | Task ID |
| `title` | string | Yes | Required. 3 to 200 characters. |
| `description` | string | Yes | Optional. Defaults to an empty string. |
| `due_date` | date | Yes | Required. Format `YYYY-MM-DD`. Cannot be in the past. |
| `priority` | string | Yes | `Low`, `Medium` or `High`. Default `Medium`. |
| `status` | string | Yes | `Pending` or `Completed`. Default `Pending`. |
| `created_at` | datetime | No | Set automatically when the task is created. |

The owner (`user`) is set automatically from your token. It cannot be sent or changed.

### 6.1 List tasks

`GET /api/tasks/`

**Optional query parameters**

| Parameter | Example | Effect |
|---|---|---|
| `status` | `?status=Pending` | Only tasks with this status (`Pending` or `Completed`) |
| `priority` | `?priority=High` | Only tasks with this priority (`Low`, `Medium`, `High`) |
| `search` | `?search=milk` | Tasks whose **title** contains the text (partial match, ignores upper/lower case) |
| `ordering` | `?ordering=-due_date` | Sort by due date. `due_date` is oldest first, `-due_date` is newest first. Default is `due_date`. |

Parameters can be combined: `/api/tasks/?status=Pending&priority=High&search=study&ordering=-due_date`

**Success: `200 OK`**

```json
[
  {
    "id": 1,
    "title": "Study DRF",
    "description": "",
    "due_date": "2026-12-23",
    "priority": "Medium",
    "status": "Pending",
    "created_at": "2026-12-18T19:26:40.124169+05:30"
  },
  {
    "id": 2,
    "title": "Buy milk",
    "description": "2 litres",
    "due_date": "2026-12-23",
    "priority": "High",
    "status": "Pending",
    "created_at": "2026-12-18T19:26:40.129113+05:30"
  }
]
```

A user with no tasks gets `[]`.

**Error: `400 Bad Request`**: invalid filter value (for example `?status=Done`):

```json
{ "status": ["Select a valid choice. Done is not one of the available choices."] }
```

### 6.2 Create a task

`POST /api/tasks/`

**Request body**: minimal:

```json
{
  "title": "Study DRF",
  "due_date": "2026-12-25"
}
```

**Request body**: all fields:

```json
{
  "title": "Buy milk",
  "description": "2 litres",
  "due_date": "2026-12-25",
  "priority": "High",
  "status": "Pending"
}
```

**Success: `201 Created`**

```json
{
  "id": 2,
  "title": "Buy milk",
  "description": "2 litres",
  "due_date": "2026-12-25",
  "priority": "High",
  "status": "Pending",
  "created_at": "2026-12-18T19:26:40.129113+05:30"
}
```

**Errors: `400 Bad Request`**

Invalid values:

```json
{
  "title": ["Title must be at least 3 characters."],
  "due_date": ["Due date cannot be in the past."],
  "priority": ["\"Urgent\" is not a valid choice."]
}
```

Missing required fields:

```json
{
  "title": ["This field is required."],
  "due_date": ["This field is required."]
}
```

Wrong date format:

```json
{ "due_date": ["Date has wrong format. Use one of these formats instead: YYYY-MM-DD."] }
```

### 6.3 Get one task

`GET /api/tasks/<id>/`, for example `/api/tasks/1/`

**Success: `200 OK`**: a single Task object (same shape as in 6.2).

**Error: `404 Not Found`**: the task does not exist **or belongs to another user**:

```json
{ "detail": "No Task matches the given query." }
```

### 6.4 Update a task (full)

`PUT /api/tasks/<id>/`

`title` and `due_date` are required. Other fields are optional.

```json
{
  "title": "Study DRF well",
  "due_date": "2026-12-25",
  "priority": "Low"
}
```

**Success: `200 OK`**: the updated Task object.

**Errors**

Missing required field, `400 Bad Request`:

```json
{ "due_date": ["This field is required."] }
```

Task not found or not yours, `404 Not Found`.

> The "due date cannot be in the past" rule applies only when the due date is changed. A task with an old due date can still be updated (for example marked as completed) without changing the date.

### 6.5 Update part of a task

`PATCH /api/tasks/<id>/`: send only the fields you want to change.

```json
{ "status": "Completed" }
```

**Success: `200 OK`**: the full updated Task object.

```json
{
  "id": 1,
  "title": "Study DRF well",
  "description": "",
  "due_date": "2026-12-23",
  "priority": "Low",
  "status": "Completed",
  "created_at": "2026-12-18T19:26:40.124169+05:30"
}
```

### 6.6 Delete a task

`DELETE /api/tasks/<id>/`

**Success: `204 No Content`**: an empty response body.

**Error: `404 Not Found`**: task does not exist or is not yours.

## 7. Error Responses

| Status | Meaning | Typical cause |
|---|---|---|
| `400 Bad Request` | Invalid input | Validation failed. The body lists each field and its problems. |
| `401 Unauthorized` | Not authenticated | No token, invalid token, expired token, or wrong login credentials. |
| `404 Not Found` | Not found | The task does not exist, or belongs to another user. |
| `405 Method Not Allowed` | Wrong HTTP method | For example `POST` to `/api/auth/me/`. |

### Error formats

**Validation errors (400):** field name → list of messages (see the examples above).

**No token (401):**

```json
{ "detail": "Authentication credentials were not provided." }
```

**Invalid or expired access token (401):**

```json
{
  "detail": "Given token not valid for any token type",
  "code": "token_not_valid",
  "messages": [
    {
      "token_class": "AccessToken",
      "token_type": "access",
      "message": "Token is invalid"
    }
  ]
}
```

When you get this error, call the refresh endpoint (section 5.3) and repeat the request. If refresh also fails, log in again.

**Wrong HTTP method (405):**

```json
{ "detail": "Method \"POST\" not allowed." }
```

## 8. Other URLs

| URL | Description |
|---|---|
| `/api/` | API root. Returns a link to the tasks endpoint. Requires a token. |
| `/admin/` | Django admin panel (superuser login). |
| `/login/`, `/register/`, `/dashboard/` | The web pages that use this API. |

## 9. Notes

- Logout is handled only in the browser (the tokens are deleted from `localStorage`). There is no logout API endpoint, and a token stays valid until it expires.
- Another user's task always returns `404`, not `403`, so its existence is not revealed.