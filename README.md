# Polar Connect

A web-based polar science information portal, developed as a student project. The codebase combines a Django REST API with an HTML, CSS and JavaScript frontend.

## Features represented in the source

- Polar knowledge and research pages.
- Media and science-topic browsing.
- Maps, polar locations and dataset visualization.
- Resource discovery and search.
- Registration, login and administration interfaces.

## Architecture

```text
Frontend (HTML, CSS, JavaScript)
             |
       Django REST API
             |
         MySQL database
```

The API includes resources for knowledge, research, media, locations, topics, datasets and users. See `api/urls.py` and `api/models.py` for the implemented routes and data models.

## Folder structure

- `frontend/`: webpage, assets, styling and JavaScript.
- `api/`: models, serializers, views, API routes and migrations.
- `backend/`: Django project configuration.
- `manage.py`: Django command-line entry point.

## Local development (improvement branch)

Use Python 3.12 or newer. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

In a second terminal:

```powershell
python -m http.server 5501 --bind 127.0.0.1 --directory frontend
```

Open http://127.0.0.1:5501/ and keep both terminals running. Optional seed commands: `seed_locations` and `seed_polar_portal`; review them before use.

### Database options

The example environment chooses a new local SQLite database for an easy demo. It does **not** import existing MySQL data. To keep using an existing MySQL installation, install `requirements-mysql.txt`, set `DB_ENGINE=mysql` and fill in the existing database connection in your private `.env`. Use a non-root local database account and back up your database before migrations.

Generate a fresh Django secret for your local environment; an empty key uses a temporary development-only key, which may reset local sessions on restart. Never commit the .env file.

### Security limits

This branch removes hardcoded settings from the current source and allows only explicit local CORS origins by default. It intentionally blocks production startup pending actual API authorization, authentication and deployment hardening. Keep development servers bound to loopback. Configuration changes alone cannot protect any exposed credentials in previous commits; rotate those credentials before use. Frontend, models and API behavior have been preserved.

## Project status

Academic/hackathon prototype. Setup and end-to-end tests have not been run as part of this documentation update. Production deployment requires configuration hardening, environment-based secrets, authorization review, dependency pinning, and testing. Do not use real credentials or personal data in the prototype.
