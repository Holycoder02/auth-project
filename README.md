# Django Authentication Prototype

A small Django project demonstrating basic registration, login, logout, and a protected dashboard.

## Requirements

- Python 3.10+ (or your system Python)
- See `requirements.txt` for pip dependencies

## Setup (local development)

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# Windows (cmd.exe)
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a local `.env` from the example (DO NOT commit `.env`):

```powershell
copy .env.example .env
# then edit .env and set a secure SECRET_KEY and DEBUG as needed
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Create a superuser (optional):

```bash
python manage.py createsuperuser
```

6. Run the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/auth/login/ to try the flows.

## Running tests

```bash
python manage.py test
```

## Notes

- Sensitive files like `.env` and `db.sqlite3` are ignored via `.gitignore`.
- `SECRET_KEY` is read from environment in `auth_project/settings.py`; do not commit real secrets.
- Current prototype includes basic flows but lacks password reset, email verification, and production hardening.

## Files of interest

- `auth_app/views.py` — registration, login, logout, dashboard views
- `auth_app/middlewares.py` — simple `auth` and `guest` decorators
- `auth_app/templates/` — templates for login, register, dashboard
- `auth_project/settings.py` — environment-backed `SECRET_KEY` change

If you'd like, I can add tests for the authentication flows or harden logout to use POST-only.
