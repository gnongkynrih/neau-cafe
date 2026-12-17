# Cafe Backend — Class Manual (16 Dec)

**Project:** Django restaurant backend (`restarurant/`)  
**Goal:** Manage restaurant categories (Create, Read, Update, Delete) using Django class-based views, Django forms, and environment variables.

> Audience: Students. Use this to recollect what we covered today: `requirements.txt`, `.env`, and Django **forms**.


---

## 🛠️ After you clone the project

Follow these steps to get the cafe backend running on your machine:

### 1. Clone the repo

```bash
git clone https://github.com/gnongkynrih/neau-cafe.git
cd neau-cafe
```

### 2. Create and activate a virtual environment

Always work inside a virtual environment so you don't install packages globally:

```bash
# Create the virtual environment (run once)
python -m venv .venv

# Activate it (macOS / Linux)
source .venv/bin/activate

# On Windows use:
# .venv\Scripts\activate
```

You should see `(.venv)` prefixed in your terminal prompt.

### 3. Install the dependencies

The project's required packages are listed in `restarurant/requirements.txt`. Install them all at once:

```bash
pip install -r restarurant/requirements.txt
```

This installs Django, the MySQL driver, python-dotenv, and their dependencies.

### 4. Set up your environment variables

Sensitive settings (secret key, database credentials) are **not** committed to git. Copy the example file and fill in your own values:

```bash
# Inside the restarurant/ folder
cd restarurant
cp .env.example .env
```

Then open `.env` in your editor and replace the placeholder values with your local database credentials and a secret key.

> ⚠️ Never commit `.env` to git — it's already listed in `.gitignore`. Commit only `.env.example`.

### 5. Apply database migrations

Create the database tables defined by the models:

```bash
python manage.py migrate
```

### 6. (Optional) Create an admin superuser

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser and navigate to the categories list/create page.

---

## 1. Project structure (relevant parts)

```
cafe/                              <- repo root
├── 16Dec.md                       <- this manual
├── .gitignore                     <- ignores .venv, __pycache__, .env, etc.
├── restarurant/                   <- Django project folder
│   ├── manage.py                  <- Django CLI entry point
│   ├── requirements.txt           <- Python dependencies
│   ├── .env                       <- local secrets (NOT committed to git)
│   ├── .env.example               <- template for .env (committed to git)
│   ├── restarurant/               <- project config package
│   │   ├── settings.py            <- Django settings (loads .env here)
│   │   └── urls.py                <- root URL config
│   ├── static/                    <- project-level static files (served by runserver)
│   │   └── css/
│   │       └── output.css         <- compiled Tailwind CSS (referenced via {% static %})
│   └── backend/                   <- categories app
│       ├── models.py              <- Category model
│       ├── forms.py               <- CategoryForm (Django Form)
│       ├── views.py               <- List/Create/Update/Delete views
│       ├── urls.py                <- app URL routes
│       └── templates/category/    <- HTML templates (create, edit, index, delete)
```

---

## 2. requirements.txt — what it is and how to install

### Purpose

`requirements.txt` is a plain-text file that lists every external Python package the project needs, with pinned versions. It makes the environment **reproducible**: anyone (you, a teammate, a server) can install the exact same versions and the app will behave the same way.

Today's file (`restarurant/requirements.txt`):

```text
asgiref==3.14.0
Django==6.1.4
mysqlclient==2.3.2
python-dotenv==1.2.4
sqlparse==0.6.1
```

| Package | What it does |
|---------|--------------|
| **Django** | The web framework we are using (models, views, templates, admin, ORM, …) |
| **asgiref / sqlparse** | Low-level libraries Django depends on |
| **mysqlclient** | Python driver to connect Django to a **MySQL** database |
| **python-dotenv** | Loads variables from a `.env` file into `os.environ` |

### How to install

Always work inside a virtual environment first so you don't pollute your global Python:

```bash
# 1. Create a virtual environment (once)
python -m venv .venv

# 2. Activate it (macOS / Linux)
source .venv/bin/activate

# 3. Install everything listed in requirements.txt
pip install -r restarurant/requirements.txt
```

To check what is installed:

```bash
pip freeze
```

To generate/update `requirements.txt` yourself:

```bash
pip freeze > restarurant/requirements.txt
```

> 🔑 **Rule of thumb:** Never commit the virtual environment (`.venv/`) to git — that's what `.gitignore` is for. Commit `requirements.txt` instead so others can recreate the environment.
---

## 3. .env — keeping secrets out of code

### Purpose

Hard-coding secrets (database passwords, secret keys, API tokens) inside `settings.py` is dangerous — especially if you push to GitHub. The `.env` file stores sensitive configuration **outside** the code and is loaded at runtime.

### How it works in this project

1. `python-dotenv` (installed via `requirements.txt`) is loaded in `restarurant/settings.py`:

   ```python
   from dotenv import load_dotenv
   load_dotenv(BASE_DIR / ".env")
   ```

2. `settings.py` reads values with `os.environ.get(...)`, falling back to defaults if missing:

   ```python
   SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'your-secret-key-here-change-me')
   ...
   'NAME': os.environ.get('DB_NAME', ''),
   'USER': os.environ.get('DB_USER', ''),
   'PASSWORD': os.environ.get('DB_PASSWORD', ''),
   ```

### Our `.env` (`restarurant/.env`) — local development only

```text
# Django environment variables (copy to .env for local dev)
DJANGO_SECRET_KEY=django-insecure-w5*^e-sc*8k8iv()gc-45nrk__lajajq+x1k4pk30x0)s&&ii$
DB_NAME=neau_cafe
DB_USER=root
DB_PASSWORD=root
DB_HOST=localhost
DB_PORT=3306
```

### `.env.example` — the safe template to share

Since `.env` contains real secrets, it is **gitignored** (see `.gitignore`). We commit `.env.example` instead so teammates know which variables to create:

```text
DJANGO_SECRET_KEY=your-secret-key-here-change-me
DEBUG=True
USE_HTTPS=False
ALLOWED_HOSTS=example.com,localhost,127.0.0.1
DB_NAME=yourdatabase
DB_USER=username
DB_PASSWORD=rootpassword
DB_HOST=localhost
DB_PORT=3306
DB_CONN_MAX_AGE=600
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### How to set up locally

```bash
# Inside restarurant/
cp .env.example .env
# then edit .env and fill in your real database credentials / secret key
```

> ⚠️ **Never** commit `.env` to git. Add it to `.gitignore`. Commit only `.env.example`.

---


---

## 4. URLs & Namespacing (`urls.py`)

Django uses URLconfs to map web addresses to views. This project has two levels:

### Project-level URLs (`restarurant/urls.py`)

This is the root URL configuration. It delegates to individual apps:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('backend/', include('backend.urls')),
    path('admin/', admin.site.urls),
]
```

| Line | What it does |
|------|--------------|
| `path('backend/', include('backend.urls'))` | Sends any request starting with `/backend/` to the app's own `urls.py` |
| `path('admin/', admin.site.urls)` | Routes to Django's built-in admin |

### App-level URLs (`restarurant/backend/urls.py`)

Each app has its own `urls.py` so routes stay modular:

```python
from django.urls import path
from . import views

app_name = "backend"

urlpatterns = [
    path('category/', views.CategoryListView.as_view(), name='category_index'),
    path('category/create/', views.CategoryCreateView.as_view(), name='category_create'),
    path('category/edit/<int:pk>/', views.CategoryUpdateView.as_view(), name='category_edit'),
    path('category/delete/<int:pk>/', views.CategoryDeleteView.as_view(), name='category_delete'),
]
```

### What `app_name` does (URL namespacing)

```python
app_name = "backend"
```

`app_name` creates a **URL namespace**. It lets you reuse the same URL name (e.g. `category_index`) across different apps without clashes. When you reverse a URL, you prefix it with the namespace:

```text
backend:category_index   →   /backend/category/
backend:category_create  →   /backend/category/create/
backend:category_edit    →   /backend/category/edit/<id>/
backend:category_delete  →   /backend/category/delete/<id>/
```

### Reverse URL lookup in views

Notice `reverse_lazy('backend:category_index')` used in the views' `success_url`. Django looks up the URL by its **namespace:name** pair rather than hard-coding `/backend/category/`. This means if you ever change the URL path, you only update it in `urls.py` — not in every view or template.

In templates you'd use it like:

```html
{% url 'backend:category_index' %}
{% url 'backend:category_edit' category.pk %}
```

---

## 5. Django Forms

### Why forms?

Django forms handle three things for us:
1. **Rendering** HTML `<input>` fields.
2. **Validation** (required fields, length limits, uniqueness, custom rules).
3. **Error display** back to the user.

### CategoryForm (`restarurant/backend/forms.py`)

We created a `ModelForm` — a Django form tied directly to the `Category` model:

```python
from django import forms
from .models import Category
from django.core.exceptions import ValidationError

class CategoryForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = Category
        fields = ['title', 'status']

        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "e.g. Appetizers, Main Course, Desserts"}
            ),
            "status": forms.CheckboxInput(),
        }

        labels = {
            "title": "Category Name",
            "status": "Available",
        }

        error_messages = {
            "title": {
                "max_length": "Category name must be at most 50 characters.",
                "min_length": "Category name must be at least 2 characters.",
                "required": "Category name is required.",
            },
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if not title:
            raise ValidationError("Category is required.")
        if len(title) > 50:
            raise ValidationError("Category cannot exceed 50 characters.")
        if len(title) < 3:
            raise ValidationError("Category must be at least 3 characters long.")
        if Category.objects.filter(title=title).exists() and not self.instance.pk:
            raise ValidationError("A category with this name already exists.")
        return title
```

Key parts explained:

| Part | Meaning |
|------|---------|
| `forms.ModelForm` | A form that maps to a database model (saves directly to the model) |
| `Meta.model = Category` | Which model this form represents |
| `Meta.fields = ['title', 'status']` | Only include these fields in the form |
| `widgets` | Customize HTML input (e.g. placeholder text, checkbox) |
| `labels` | Human-readable text shown beside each field |
| `error_messages` | Override Django's default validation messages |
| `clean_title()` | Custom field-level validation (runs for the `title` field) |

### Wiring the form into views (`restarurant/backend/views.py`)

We used Django's generic class-based views (CBVs) — each one handles a specific CRUD operation:

```python
from django.shortcuts import render
from .forms import CategoryForm
from .models import Category
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

class CategoryListView(ListView):
    model = Category
    template_name = 'category/index.html'
    context_object_name = 'categories'
    paginate_by = 10  # Number of categories to display per page

class CategoryCreateView(CreateView):
    model = Category
    template_name = 'category/create.html'
    form_class = CategoryForm
    success_url = reverse_lazy('backend:category_index')

class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'category/edit.html'
    form_class = CategoryForm
    success_url = reverse_lazy('backend:category_index')

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'category/delete.html'
    success_url = reverse_lazy('backend:category_index')
```

| View class | CRUD operation | What it does |
|------------|---------------|--------------|
| `ListView` | **Read** | Displays a list of all categories (paginated by 10). Passes them to the template as `categories`. |
| `CreateView` | **Create** | Renders `CategoryForm` for adding a new category. On success, redirects to the category list. |
| `UpdateView` | **Update** | Loads an existing category by primary key (`pk`) into `CategoryForm` for editing. |
| `DeleteView` | **Delete** | Confirms deletion of a category by `pk`, then removes it from the database. |

Each CBV sets:
- `model = Category` — which database model to operate on
- `template_name` — which HTML template to render
- `form_class = CategoryForm` — (for Create/Update) which form to use
- `success_url = reverse_lazy('backend:category_index')` — where to redirect after success, using the URL namespace

### Rendering the form in a template (`category/create.html`)

```html
{% extends 'base.html' %}
{% block content %}
    <h3>Create Category</h3>

    <form method="POST" novalidate>
        {% csrf_token %}
        {{ form.title.label_tag }} {{ form.title }}
        {% if form.title.errors %}
            <div class="error">{{ form.title.errors }}</div>
        {% endif %}
        {{ form.status.label_tag }} {{ form.status }}
        <button type="submit">Create Category</button>
    </form>
{% endblock %}
```

Important template details:

| Tag | Purpose |
|-----|---------|
| `method="POST"` | Sends form data to the server securely |
| `{% csrf_token %}` | Django CSRF protection — **required** on POST forms |
| `{{ form.title.label_tag }}` | Renders the `<label>` for the title field |
| `{{ form.title }}` | Renders the actual `<input>` HTML |
| `{{ form.title.errors }}` | Shows validation errors if the field is invalid |
| `novalidate` | Disables browser HTML5 validation so Django handles it |

### The model behind the form (`models.py`)

```python
class Category(models.Model):
    title = models.CharField(max_length=50, unique=True, db_index=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['title']
```

The form's `title` field maps to `Category.title`, and `status` maps to `Category.status`.

---

## 6. Static files (CSS) — making `output.css` load

### The problem

Your `base.html` already references the compiled Tailwind CSS correctly:

```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/output.css' %}">
```

But in development, Django's `runserver` only serves static files it can **find**. By default it looks in:
1. Each app's own `static/` folder — your `backend` app has **no** `static/` folder.
2. Any folder listed in `STATICFILES_DIRS` — **was not set**, so your project-level `static/` folder was invisible → 404 on `/static/css/output.css`.

### The fix (`restarurant/restarurant/settings.py`)

Tell Django where the project-level static folder lives, and make `STATIC_URL` root-relative so `{% static %}` works from any page (not just `/`):

```python
STATIC_URL = '/static/'

STATICFILES_DIRS = [BASE_DIR / 'static']
```

| Setting | What it does |
|---------|--------------|
| `STATIC_URL = '/static/'` | The URL prefix browsers use to request static files. The leading `/` makes it root-relative so links work from any page path (e.g. `/backend/category/create/`). Without it, the link becomes relative to the current URL and breaks. |
| `STATICFILES_DIRS = [BASE_DIR / 'static']` | Extra directories `runserver` searches for static files — here, your project-level `static/` folder where `css/output.css` lives. |

### How it fits together

- `base.html` (in `restarurant/templates/`) calls `{% static 'css/output.css' %}` → Django resolves it to `/static/css/output.css` → `runserver` serves `restarurant/static/css/output.css` → **HTTP 200**.

> 💡 No `collectstatic` is needed in development — that's only for production deployment. `runserver` serves the source files directly.

### Common gotcha: use your venv Python

When running the server, use the virtual environment's Python, not the system one:

```bash
# From restarurant/
/Users/gordon/Pyrshang/cafe/.venv/bin/python manage.py runserver
```

(or activate the venv first with `source .venv/bin/activate`, then `python manage.py runserver`)

---

## 7. Quick checklist — run the app today

```bash
# 1. Enter the project folder
cd restarurant

# 2. Activate virtual env (macOS / Linux)
source ../.venv/bin/activate   # or wherever .venv lives

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment
cp .env.example .env
# edit .env with your DB credentials

# 5. Apply database migrations
python manage.py migrate

# 6. Create a superuser (optional, for admin)
python manage.py createsuperuser

# 7. Run the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` and navigate to the categories list/create page.

---

## 8. Summary for students

| Topic | What we did | Key file(s) |
|-------|-------------|-------------|
| **requirements.txt** | Listed pinned Python dependencies; installed with `pip install -r requirements.txt` inside a venv | `restarurant/requirements.txt` |
| **.env** | Stored `SECRET_KEY` and DB credentials outside code; loaded via `python-dotenv` in `settings.py`; `.env` is gitignored, `.env.example` is shared | `restarurant/.env`, `.env.example`, `restarurant/settings.py` |
| **URLs & namespacing** | Wired project-level and app-level `urls.py`; used `app_name = "backend"` for URL namespaces; reversed URLs with `backend:name` | `restarurant/urls.py`, `backend/urls.py` |
| **Views** | Built four class-based views (ListView, CreateView, UpdateView, DeleteView) for full CRUD on categories | `backend/views.py` |
| **Forms** | Built `CategoryForm` (a `ModelForm`) with widgets, labels, custom messages, and `clean_title()` validation; wired into `CreateView`/`UpdateView`; rendered with `{% csrf_token %}` in templates | `backend/forms.py`, `backend/views.py`, `backend/templates/category/create.html` |
| **Static files** | Served `static/css/output.css` in dev by adding `STATICFILES_DIRS = [BASE_DIR / 'static']` and setting `STATIC_URL = '/static/'` in `settings.py`; referenced in `base.html` via `{% static 'css/output.css' %}` | `restarurant/restarurant/settings.py`, `restarurant/templates/base.html`, `restarurant/static/css/output.css` |

---

*End of manual. Happy coding!* 🚀
