# Personal Business Portfolio & Editorial Blog Platform

A production-oriented, database-driven personal business portfolio and editorial publishing platform built with **React + Vite + Tailwind CSS + Motion** on the frontend and **Django + Django REST Framework + PostgreSQL + CKEditor 5** on the backend.

## Architecture Overview

- **Frontend (`frontend/`)**: React 19 + Vite 6 single-page portfolio (`/`) paired with dedicated editorial blog routes (`/blogs`, `/blogs/:slug`) and a custom 404 page. Design tokens (`--bg-primary`, `--accent`, etc.) are dynamically synced from Django's `BrandingSettings`.
- **Backend (`backend/`)**: Modular Django 5.2 application split into `core`, `portfolio`, `blog`, `seo`, and `enquiries`, backed by **PostgreSQL** and exposed via clean REST endpoints (`/api/...`).
- **SEO & Server-Side Metadata Injection (`apps/seo/views.py`)**: Django serves the compiled Vite `frontend/dist/index.html` shell for public routes (`/`, `/blogs`, `/blogs/<slug>`), dynamically injecting page-specific `<title>`, `<meta name="description">`, canonical URLs, Open Graph, Twitter Cards, JSON-LD (`Person`, `ProfilePage`, `WebSite`, `BlogPosting`, `BreadcrumbList`), and semantic fallback HTML for crawlers—returning genuine HTTP `404` for unknown or unpublished blog slugs and `301` redirects for changed slugs without requiring frontend rebuilds.

## Prerequisites

- **Python** 3.12+ (tested on Python 3.14)
- **Node.js** 20+ & **npm**
- **PostgreSQL** 15+

## Installation & Setup

### 1. Backend Setup (Django + PostgreSQL)

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `backend/.env` with your PostgreSQL credentials (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`) and a strong `DJANGO_SECRET_KEY`.

Ensure your PostgreSQL database exists, then run migrations:

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 2. Loading Demonstration Content (Optional / Local Development Only)

To populate realistic demonstration content and local editorial photography (all records marked `is_demo_data=True`):

```bash
python manage.py seed_demo_data
```

> **Note:** Do not run `seed_demo_data` in production unless you intend to replace each record via Django Admin.

### 3. Frontend Setup (React + Vite)

```bash
cd frontend
npm install
cp .env.example .env
```

## Running the Application

### Production-Style Single-Origin Serving (Recommended for Full SSR/SEO Verification)

1. Build the React frontend and collect Django static files:
   ```bash
   npm --prefix frontend run build
   backend/.venv/bin/python backend/manage.py collectstatic --noinput
   ```
2. Start Django:
   ```bash
   backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000
   ```
3. Visit `http://127.0.0.1:8000/`, `http://127.0.0.1:8000/blogs`, and `http://127.0.0.1:8000/admin/`.

### Split Development Mode (Hot Reload)

Run Django on port `8000` and Vite on port `5173` (`vite.config.js` proxies `/api`, `/media`, `/admin`, `/sitemap.xml`, and `/robots.txt` to Django):

```bash
# Terminal 1
backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000

# Terminal 2
npm --prefix frontend run dev
```

## Running Tests

Run the Django integration test suite against PostgreSQL:

```bash
backend/.venv/bin/python backend/manage.py test apps.core.tests
```

## Content, Blog & SEO Management

- **Replacing Demonstration Content**: Log into `/admin/`, update `Personal Profile`, `Site Settings`, `Branding & Design Tokens`, and each `Portfolio Sections` model. Toggle `Homepage Section Visibility` to hide any optional section cleanly. Enable `enable_live_contact_links` in `Site Settings` once real phone/email/WhatsApp details are entered.
- **Publishing Blog Articles**: Create articles under `Editorial Blog Platform -> Blog Articles` using the CKEditor 5 rich text editor. Articles support `Draft`, `Published`, and `Scheduled` statuses, secure draft preview links (`?preview=<token>`), automatic reading time calculation, backend HTML sanitization (`bleach`), and automatic `SlugRedirect` creation when slugs change.
- **Managing SEO**: Configure `Global SEO Settings`, `Homepage SEO`, `Blog Listing SEO`, and per-article SEO fields (including SERP preview) directly in `/admin/`. `/sitemap.xml` and `/robots.txt` update dynamically from published database records.

## Production Deployment Considerations

- Set `DJANGO_DEBUG=False` and configure `DJANGO_ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, `CSRF_TRUSTED_ORIGINS`, and `SITE_BASE_URL` in `.env`.
- Enable `SECURE_SSL_REDIRECT=True`, `SESSION_COOKIE_SECURE=True`, and `CSRF_COOKIE_SECURE=True` behind HTTPS.
- Serve Django with Gunicorn (`gunicorn config.wsgi:application`) behind Nginx/Caddy, and configure S3-compatible object storage for `MEDIA_ROOT` in multi-instance deployments.
