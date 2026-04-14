# Django Practice Project

Simple practice project built from scratch with Django for Python web development training.

## Overview

This app is a basic project and task manager.

- Create projects
- Create tasks linked to a project
- View all projects
- View all tasks
- View task list inside each project

The goal is to practice core Django concepts:

- URL routing
- Views and templates
- Forms
- Models and relationships (`Project` -> `Task`)
- Static files (CSS styling)

## Tech Stack

- Python
- Django
- SQLite (default Django database)

## Project Structure

- `manage.py`: Django management entry point
- `mysite/`: project settings and root config
- `myapp/`: app with models, views, forms, templates, and static files
- `db.sqlite3`: local database (auto-created after migrations)

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/vanstrouble/django-prectice-project-01.git
cd djangoproject
```

### 2. Create and activate a virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install django
```

### 4. Run migrations

```bash
python manage.py migrate
```

This command creates `db.sqlite3` automatically if it does not exist.

### 5. Start development server

```bash
python manage.py runserver
```

Open in browser:

- `http://127.0.0.1:8000/`

## Main Routes

- `/` Home
- `/about/` About
- `/projects/` Projects list
- `/projects/create/` Create project
- `/projects/<id>/` Project details
- `/tasks/` Tasks list
- `/tasks/create/` Create task

## Screenshots
### Home

<p>
	<img src="screnshots/django-02.png" alt="Home" width="900" />
</p>

Landing page with a short introduction and navigation menu.

### About

<p>
	<img src="screnshots/django-03.png" alt="About" width="900" />
</p>

Static information page for content and layout practice.

### Projects List

<p>
	<img src="screnshots/django-04.png" alt="Projects" width="900" />
</p>

Shows available projects and direct access to each project detail.

### Tasks List

<p>
	<img src="screnshots/django-05.png" alt="Tasks" width="900" />
</p>

Displays all tasks with their associated project name and status buttons.

### Create Task

<p>
	<img src="screnshots/django-06.png" alt="Create Task" width="900" />
</p>

Form to create tasks with title, description, and project relation.

### Create Project

<p>
	<img src="screnshots/django-01.png" alt="Create Project" width="900" />
</p>

Simple form to add a new project by name.

## Notes

- This is a learning project, focused on fundamentals.
- UI is intentionally simple, with custom CSS improvements over default Django styles.
