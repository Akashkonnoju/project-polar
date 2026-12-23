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

## Local development

The repository currently has no pinned dependency file. Create an isolated Python environment and install compatible versions of Django, Django REST Framework, django-cors-headers and a MySQL driver (such as mysqlclient). Configure a local MySQL database and the Django settings for your environment before starting.

```bash
python manage.py migrate
python manage.py runserver
```

Serve the `frontend/` directory with a local static web server and open its `index.html`. The frontend expects a local API at port 8000. The API is mounted at `/api/`.

The project includes optional development seed commands `seed_locations` and `seed_polar_portal`. Review them before running.

## Project status

Academic/hackathon prototype. Setup and end-to-end tests have not been run as part of this documentation update. Production deployment requires configuration hardening, environment-based secrets, authorization review, dependency pinning, and testing. Do not use real credentials or personal data in the prototype.
