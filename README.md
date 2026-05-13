# Student Management System

A basic student management system built with Django and SQLite, supporting student CRUD operations and simple search functionality.

## Tech Stack

- **Backend**: Python 3 + Django 6
- **Database**: SQLite
- **Frontend**: Django Templates + Bootstrap 5

## Features

- Student CRUD (Create, Read, Update, Delete)
- Search by student ID or name
- Filter by active/inactive status
- Pagination (10 per page)
- Django admin integration
- Form validation

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run migrations

```bash
python manage.py migrate
```

### 3. Create admin user (optional)

```bash
python manage.py createsuperuser
```

### 4. Start development server

```bash
python manage.py runserver
```

### 5. Access the application

- Student management: http://localhost:8000
- Django admin: http://localhost:8000/admin

## Project Structure

```
testQorder/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── student_management/       # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── students/                 # Students app
    ├── models.py             # Student model
    ├── admin.py              # Admin configuration
    ├── forms.py              # StudentForm
    ├── views.py              # Class-based views
    ├── urls.py               # URL routing
    └── templates/students/
        ├── base.html
        ├── student_list.html
        ├── student_detail.html
        ├── student_form.html
        └── student_confirm_delete.html
```

## Data Model

### Student

| Field | Type | Description |
|-------|------|-------------|
| student_id | CharField(20) | Unique student number |
| name | CharField(100) | Student name |
| gender | CharField(1) | M/F/O |
| birth_date | DateField | Date of birth |
| email | EmailField | Contact email |
| phone | CharField(15) | Phone number |
| address | TextField | Home address (optional) |
| enrollment_date | DateField | Enrollment date |
| is_active | BooleanField | Active status (default: True) |
