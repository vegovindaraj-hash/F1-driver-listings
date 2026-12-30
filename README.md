# F1 Drivers — 2025 Opening Lineup

A full-stack **Django + MySQL** web application showcasing the 20 drivers from the 2025 Formula 1 opening lineup. Features secure session-based authentication, a cinematic dark/light motorsport interface, live multi-field search, team quick-filter chips, sorting, an accessible Driver Spotlight modal, and Django administration.

> **Disclaimer:** *F1 Drivers* is an unofficial fan-made educational project and is not affiliated with, endorsed by, or connected to Formula One Licensing B.V., the FIA, or any Formula 1 team or driver. All driver names, team names, logos, and photographs remain the property of their respective rights holders. Local driver photograph files are excluded from Git via `.gitignore` unless redistribution rights are confirmed.

---

## Features

- **Authentication & Sessions**
  - User registration (`UserCreationForm`), secure login (`AuthenticationForm`), and CSRF-protected `POST`-only logout.
  - Redirects already-authenticated users away from login/registration directly to the grid.
  - Open-redirect-safe `?next=` handling validated via Django's `url_has_allowed_host_and_scheme`.
  - Accessible split-screen auth UI with independent show/hide password toggles and live validator requirements.
- **2025 Driver Roster & Discovery**
  - Displays all 20 opening-lineup drivers with team colours, racing numbers, nationalities (with broadcast-style 3-letter ISO badges), and local studio portraits.
  - Instant client-side search across name, team, nationality, and racing number (supports `#44` or `44`).
  - Team quick-filter chips with team-specific colours and live driver counts, synchronized with the team `<select>` and URL query parameters (`?q=&team=&sort=`).
  - Sorting by name (A–Z / Z–A), racing number, and team.
- **Driver Spotlight Modal**
  - Native `<dialog>` modal displaying each driver's existing database profile (name, team, racing number, nationality, team colour hex swatch, and portrait) — no invented statistics.
  - Keyboard navigation (`Escape`, `ArrowLeft`, `ArrowRight`), focus return, and one-click `Show all <Team>` filtering.
- **Design, Themes & Accessibility**
  - Dark mode by default (obsidian, charcoal, racing red, white) with a light mode toggle saved across pages via `localStorage`.
  - `Rajdhani` and `Inter` loaded optionally via Google Fonts, with crisp offline system fallbacks (`Bahnschrift`, `Segoe UI`, `system-ui`).
  - Responsive across desktop, tablet, and mobile viewports (`390px` to `1440px+`), keyboard-first focus outlines, skip links, ARIA live regions, and `@media (prefers-reduced-motion: reduce)` support.
- **Administration & Data Storage**
  - MySQL-backed Django ORM (`Driver` model) with search and team filtering in Django Admin (`/admin/`).
  - Staff-only Admin shortcut shown in the landing-page navigation bar.

---

## Technologies Used

| Layer | Stack |
|---|---|
| Backend | Python `3.14`, Django `5.2.20` |
| Database | MySQL (`mysqlclient` `2.3.2`) |
| Media utility | Pillow `13.0.0` (used by `download_hd_photos.py`) |
| Frontend | Vanilla HTML5, CSS3 (custom properties, Grid, `<dialog>`), ES5/ES6 JavaScript (zero JS/CSS frameworks) |
| Configuration | Standard-library `.env` loader in `f1project/settings.py` (no `python-dotenv` required) |

---

## Architecture & Project Structure

```text
F1Drivers/
├── manage.py                       # Django CLI entry point
├── requirements.txt                # Minimal pinned Python dependencies
├── .env.example                    # Safe environment variable template
├── .gitignore                      # Excludes secrets, venv, backups, dumps, third-party photos
├── add_drivers.py                  # Seeds the 20 opening-lineup Driver rows into MySQL
├── download_hd_photos.py           # Optional helper to fetch & SHA-256 verify local PNG portraits
├── update_photos.py                # Legacy OpenF1 headshot URL updater (syntax-validated)
├── f1project/
│   ├── settings.py                 # Env-based Django & MySQL settings, dev/prod security flags
│   ├── urls.py                     # Root URL config (/admin/ and drivers.urls)
│   ├── wsgi.py / asgi.py           # Deployment entry points
└── drivers/
    ├── models.py                   # Driver model (name, team, number, nationality, image, team_color)
    ├── admin.py                    # DriverAdmin list/search/filter config
    ├── views.py                    # Auth views, safe ?next= validation, @login_required home view
    ├── urls.py                     # login (/), register (/register/), home (/home/), logout (/logout/)
    ├── migrations/0001_initial.py  # Initial Driver table migration (AutoField PK)
    ├── templates/
    │   ├── base.html               # Shared layout, anti-FOUC theme init, font links, theme.js
    │   ├── home.html               # Authenticated 2025 roster, controls, cards, Spotlight modal
    │   ├── login.html              # Split-screen login view
    │   └── register.html           # Split-screen registration view
    └── static/
        ├── css/
        │   ├── theme.css           # Dark/light design tokens & typography scale
        │   ├── app.css             # Landing page, cards, modal & shared component styles
        │   └── auth.css            # Split-screen authentication layout styles
        ├── js/
        │   ├── theme.js            # Shared theme switcher (localStorage synced)
        │   ├── app.js              # Search, chips, sorting, URL sync, reveals, Spotlight modal
        │   └── auth.js             # Accessible password visibility toggles
        └── images/drivers/         # Locally stored HD PNG cutouts (gitignored)
```

---

## Windows Installation

1. **Clone or open the project folder:**
   ```powershell
   cd C:\path\to\F1Drivers
   ```
2. **Create and activate a virtual environment:**
   ```powershell
   py -3.14 -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. **Install dependencies:**
   ```powershell
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
   *(If `mysqlclient` requires build tools on your machine, install the official binary wheel for your Python version or Visual C++ Build Tools.)*

---

## MySQL Database Setup

Create a dedicated MySQL database and user (do **not** reuse a personal/admin password):

```sql
CREATE DATABASE your_mysql_database_name CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'your_mysql_username'@'localhost' IDENTIFIED BY 'your_strong_mysql_password';
GRANT ALL PRIVILEGES ON your_mysql_database_name.* TO 'your_mysql_username'@'localhost';
FLUSH PRIVILEGES;
```

---

## Environment Variable Configuration

1. Copy the template file:
   ```powershell
   Copy-Item .env.example .env
   ```
2. Generate a unique Django secret key:
   ```powershell
   .\venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```
3. Edit `.env` and fill in every placeholder:
   ```ini
   DJANGO_SECRET_KEY=replace-with-a-long-random-secret-key
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   DJANGO_CSRF_TRUSTED_ORIGINS=

   DB_NAME=your_mysql_database_name
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_HOST=localhost
   DB_PORT=3306
   ```

> **Fail-fast behavior:** `f1project/settings.py` raises `ImproperlyConfigured` if `DJANGO_SECRET_KEY`, `DB_NAME`, `DB_USER`, or `DB_PASSWORD` is missing or blank — there are no silent insecure defaults. Existing shell environment variables take precedence over `.env`.

---

## Migrations, Seed Data & Running the Server

```powershell
# 1. Verify configuration
.\venv\Scripts\python.exe manage.py check

# 2. Apply migrations (on a fresh database)
.\venv\Scripts\python.exe manage.py migrate

# 3. Seed the 20 drivers from the 2025 opening lineup
.\venv\Scripts\python.exe add_drivers.py

# 4. (Optional) Create an admin account for /admin/
.\venv\Scripts\python.exe manage.py createsuperuser

# 5. Start the local development server
.\venv\Scripts\python.exe manage.py runserver
```

Visit `http://127.0.0.1:8000/` (or `http://localhost:8000/`).

---

## Driver Photograph Setup

Driver portraits are served locally from `drivers/static/images/drivers/` via Django's `AppDirectoriesFinder` (no `STATICFILES_DIRS` duplication needed).

- **Local files:** Place authorized PNG driver headshots in `drivers/static/images/drivers/` matching the paths stored in `Driver.image` (e.g., `/static/images/drivers/2025-ham-98b4607f4ce3.png`).
- **Automated setup helper:** After seeding the 20 drivers, you may optionally run `download_hd_photos.py` — it checks PNG format, minimum resolution, and SHA-256 digests, writes atomically, creates a JSON backup of prior `image` values, and updates only the `image` column:
  ```powershell
  .\venv\Scripts\python.exe download_hd_photos.py
  ```
- **Fallback behavior:** If any photograph is missing or fails to load, the UI automatically falls back to a styled racing-number placeholder.
- **Rights notice:** Original portraits belong to their respective rights holders. Only obtain and use photographs for which you hold appropriate permissions. Do **not** publish third-party portraits to a public repository unless redistribution rights are confirmed (the folder is excluded by default in `.gitignore`).
- **Note on `update_photos.py`:** Legacy script targeting OpenF1 remote `headshot_url` values; its syntax is valid, but it is not needed when using local HD portraits.

---

## Development vs. Production & HTTPS

`f1project/settings.py` separates local HTTP development from production hardening using `DJANGO_DEBUG`:

- **Local development (`DJANGO_DEBUG=True`):**
  - HTTPS-only flags stay disabled so `http://127.0.0.1:8000` works cleanly.
  - `ALLOWED_HOSTS` defaults to `localhost,127.0.0.1`.
  - Baseline headers (`SESSION_COOKIE_HTTPONLY`, `SECURE_CONTENT_TYPE_NOSNIFF`, `X_FRAME_OPTIONS = "DENY"`, `SECURE_REFERRER_POLICY = "same-origin"`) remain active.
- **Production (`DJANGO_DEBUG=False`):**
  - Automatically enables `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS=31536000`, `SECURE_HSTS_INCLUDE_SUBDOMAINS`, and `SECURE_HSTS_PRELOAD` (each overridable via its `DJANGO_*` env var).
  - Always set a fresh 50+ character random `DJANGO_SECRET_KEY`, explicit domain(s) in `DJANGO_ALLOWED_HOSTS`, HTTPS origin(s) in `DJANGO_CSRF_TRUSTED_ORIGINS`, a non-root least-privilege MySQL user, and run:
    ```powershell
    .\venv\Scripts\python.exe manage.py check --deploy
    .\venv\Scripts\python.exe manage.py collectstatic
    ```
  - Serve behind a production WSGI/ASGI server (e.g., Gunicorn/Waitress/Uvicorn) and TLS-terminating reverse proxy (Nginx/Caddy) — never use `runserver` in production.
  - If credentials or a secret key were ever stored in source control before `.env` migration, rotate both immediately prior to publishing or deploying.

---

## Manual Live MySQL Verification Checklist

1. Start MySQL and run `.\venv\Scripts\python.exe manage.py runserver`.
2. Open `http://127.0.0.1:8000/home/` while signed out — confirm redirect to `/?next=/home/`.
3. Register a temporary test user via `/register/` (test password mismatch and duplicate username alerts first).
4. Sign in with wrong credentials (verify error alert), then with valid credentials (confirm redirect to `/home/`).
5. Confirm all 20 driver portraits render, test search (`#44`, team, nationality), team chips, sort dropdown, Spotlight modal (`ArrowLeft`/`ArrowRight`/`Esc`), and Dark/Light toggle persistence across reload.
6. Confirm visiting `/` or `/register/` while signed in redirects back to `/home/`.
7. Click **Logout** (POST + CSRF), confirm redirect to `/`, and confirm `/home/` requires login again.
8. Optionally delete the temporary test user in Django Admin (`/admin/`).

---

## Future Improvements

- Migrate `Driver.image` from `URLField` to a `CharField` (or `ImageField`) with a planned migration so Django Admin accepts local `/static/...` paths directly.
- Upgrade `DEFAULT_AUTO_FIELD` to `BigAutoField` via an approved migration (`AlterField` on `Driver.id`) if scaling beyond standard integer IDs.
- Add automated Django `TestCase` / Playwright end-to-end test suites inside `drivers/tests.py`.
- Replace hardcoded `add_drivers.py` data with a versioned fixture or management command supporting future season lineups.
- Configure email delivery (`EMAIL_BACKEND`) and a password-reset workflow when deploying publicly.
- Serve optimized WebP/AVIF portrait derivatives (with PNG fallbacks) and add structured logging/error monitoring in production.
