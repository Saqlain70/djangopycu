# Django CRUD Tasks

Full-Python task manager — **Django + HTMX + MongoDB**. No JavaScript frameworks, no REST API, no Node.js.

## Stack
- **Backend**: Django 5
- **Frontend**: Django Templates + HTMX (interactive, no JS framework)
- **Database**: MongoDB via PyMongo
- **Interactivity**: HTMX (partial page updates without writing JS)

## Quick Start

### 1. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env and set your MONGODB_URI
```

### 4. Run the server
```bash
python manage.py runserver
```

Open http://localhost:8000

## Features
- ✅ Create tasks with title, description, completed status
- ✅ Edit tasks inline (no page reload)
- ✅ Delete tasks with confirmation
- ✅ Toggle completed/pending instantly
- ✅ All updates happen without full page refresh (HTMX)
- ✅ MongoDB for persistence
- ✅ Validation with error messages

## Project Structure
```
django-crud/
  core/
    settings.py   → Django config, MongoDB URI
    urls.py       → Root URL routing
    wsgi.py       → WSGI entry point
  tasks/
    views.py      → All CRUD logic
    urls.py       → Task URL routes
    db.py         → MongoDB connection
    templates/
      tasks/
        base.html           → Base layout + styles
        index.html          → Main page
        partials/
          task_list.html    → Task cards (swapped by HTMX)
          edit_form.html    → Inline edit form (swapped by HTMX)
  manage.py
  requirements.txt
  .env
```
