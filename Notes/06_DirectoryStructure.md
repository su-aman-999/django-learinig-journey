# Django 5 Project Directory Structure in Detail


## 📁 Folder Structure

```
ch4/                          # Outer Project Folder/Root Folder
│
├── ch4/                      # Inner Project Folder/Main Django project configuration folder
│   │
│   ├── __pycache__/          # Python compiled cache files
│   │   ├── __init__.cpython-313.pyc
│   │   ├── settings.cpython-313.pyc
│   │   ├── urls.cpython-313.pyc
│   │   └── wsgi.cpython-313.pyc
│   │
│   ├── __init__.py           # Marks this directory as a Python package
│   ├── asgi.py               # Entry point for ASGI(Asynchronous Server Gateway Interface) servers (async support)
│   ├── settings.py           # Main configuration file of the project
│   ├── urls.py               # URL routing of the project
│   └── wsgi.py               # Entry point for WSGI (Web Server Gateway Interface`) servers (deployment)
│
├── venv/                     # Virtual Environment for project dependencies
│   │
│   ├── Lib/
│   │   └── site-packages/    # Installed Python libraries
│   │       ├── django/       # Django framework files
│   │       ├── asgiref/      # ASGI reference library
│   │       ├── pip/          # Python package installer
│   │       ├── sqlparse/     # SQL formatting library used by Django
│   │       └── tzdata/       # Timezone data
│   │
│   ├── Scripts/              # Executable scripts (activate, pip, python)
│   ├── pyvenv.cfg            # Virtual environment configuration
│   ├── CACHEDIR.TAG
│   └── .gitignore
│
├── db.sqlite3                # Default SQLite database created by Django
│
└── manage.py                 # Command-line utility to manage the project
```

---
