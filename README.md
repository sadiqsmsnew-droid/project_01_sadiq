# Senior Software Developer Portfolio (Django + SQLite)

A responsive, recruiter-focused personal portfolio built with Django, SQLite, HTML, CSS and Bootstrap 5. All portfolio content is managed through the protected Django Admin panel. Visitors can view the portfolio and submit a contact message; they cannot edit portfolio content.

## Included features

- Responsive senior software developer landing page
- Profile, professional title, about section and profile photo
- Resume/CV upload and download link
- Skills with categories and proficiency bars
- Work experience timeline
- Projects with screenshots, technology tags, GitHub and live-demo links
- Education and certifications
- LinkedIn, GitHub, email, phone and website links
- Contact form; submissions are stored in SQLite and visible in Admin
- Django Admin management for all content
- SQLite database; uploaded media stored in the `media/` directory

## Requirements

- Windows 10/11, macOS or Linux
- Python 3.10 or newer (Python 3.11/3.12 recommended)
- Internet connection for installing packages and loading Bootstrap/Google Fonts CDN

## 1. Extract and open the project

Extract `senior_developer_portfolio.zip`. Open a terminal/Command Prompt inside the extracted `senior_developer_portfolio` folder (the folder containing `manage.py`).

## 2. Create a virtual environment

### Windows
```bat
py -m venv venv
venv\Scripts\activate
```

If `py` is not recognized, use `python -m venv venv`.

### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Create the SQLite database

```bash
python manage.py migrate
```

## 5. Create your private admin login

```bash
python manage.py createsuperuser
```

Enter your username, email and a strong password. Keep these credentials private.

## 6. Start the website locally

```bash
python manage.py runserver
```

Open:
- Public portfolio: http://127.0.0.1:8000/
- Admin dashboard: http://127.0.0.1:8000/admin/

Stop the server with `CTRL + C`.

## 7. Add your real information (Admin only)

1. Open `http://127.0.0.1:8000/admin/`.
2. Sign in using the superuser credentials created above.
3. Open **Profile** and add your name, senior developer title, headline, introduction, detailed About text, email, phone, location and social links.
4. Upload a square or portrait profile photo (JPG/PNG) and your resume PDF.
5. Add entries under **Skills**, **Experience**, **Projects**, **Education** and **Certifications**.
6. For projects, upload a relevant screenshot and add technology names separated by commas.
7. Visit the public home page and refresh it to see the changes.

Only one Profile record is allowed. All other sections support multiple entries. You do not need to edit source code to update portfolio content.

## 8. Important file and database locations

- SQLite database: `db.sqlite3`
- Uploaded profile/project/certificate images and resume: `media/`
- CSS: `static/css/style.css`
- JavaScript: `static/js/main.js`
- Templates: `templates/portfolio/`
- Django admin customisation: `portfolio/admin.py`

Back up both `db.sqlite3` and the `media/` folder regularly. They contain your portfolio data and uploaded files.

## 9. Hosting options

### Option A — PythonAnywhere (recommended for a simple SQLite portfolio)

PythonAnywhere supports Django and persistent application files, making it a practical option for a small SQLite-backed personal website. Its dashboard labels can change, so follow the current PythonAnywhere Django setup guide as well.

1. Create a PythonAnywhere account and choose a plan that supports your intended web app and custom domain.
2. Upload the extracted project folder (or clone your Git repository) into your PythonAnywhere home directory.
3. Create a virtual environment, for example:
   ```bash
   python3.11 -m venv ~/.virtualenvs/portfolio
   source ~/.virtualenvs/portfolio/bin/activate
   pip install -r ~/senior_developer_portfolio/requirements.txt
   ```
4. In the PythonAnywhere **Web** tab, create a new web app and choose manual configuration with the same Python version.
5. Set the virtualenv path to your portfolio virtual environment.
6. Edit the WSGI configuration file and point it to the project:
   ```python
   import os
   import sys
   project_home = "/home/YOUR_USERNAME/senior_developer_portfolio"
   if project_home not in sys.path:
       sys.path.insert(0, project_home)
   os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio_project.settings")
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
7. In the Web tab, configure the source code directory and static files mapping:
   - URL: `/static/`
   - Directory: `/home/YOUR_USERNAME/senior_developer_portfolio/staticfiles`
   - URL: `/media/`
   - Directory: `/home/YOUR_USERNAME/senior_developer_portfolio/media`
8. Open a Bash console and run:
   ```bash
   cd ~/senior_developer_portfolio
   source ~/.virtualenvs/portfolio/bin/activate
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   python manage.py check --deploy
   ```
9. Set environment variables in your hosting configuration:
   - `SECRET_KEY`: a long, unique secret value
   - `DEBUG`: `False`
   - `ALLOWED_HOSTS`: your PythonAnywhere domain, and your custom domain if configured
   - `CSRF_TRUSTED_ORIGINS`: full HTTPS origin(s), e.g. `https://yourname.pythonanywhere.com`
10. Ensure the database and media directories are writable by your web app user. Reload the web app from the Web tab.
11. Open your public domain and test the home page, images, resume download, contact form and `/admin/`.

Do not use the example `SECRET_KEY` in production. Do not expose the admin password or upload database/media backups to a public repository.

### Option B — Your own Linux VPS

1. Point your domain's DNS A record to your VPS IP address.
2. Install Python, pip, venv and Nginx using your Linux distribution's package manager.
3. Copy the project to the server and create a virtual environment.
4. Install requirements and create a production secret key.
5. Set `DEBUG=False`, `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` as environment variables.
6. Run:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   python manage.py check --deploy
   ```
7. Run Django through Gunicorn behind Nginx. A basic test command is:
   ```bash
   gunicorn portfolio_project.wsgi:application --bind 127.0.0.1:8001
   ```
   For a real deployment, configure Gunicorn as a systemd service and Nginx as the public reverse proxy. Configure Nginx to serve `/static/` from `staticfiles/` and `/media/` from `media/`.
8. Enable HTTPS with a trusted TLS certificate (for example, Let's Encrypt), then test the website and admin.

Use a persistent disk and regular backups for `db.sqlite3` and `media/`. SQLite is appropriate for a personal portfolio with modest traffic. If you later expect heavy concurrent writes or substantial traffic, plan a database migration before scaling.

## 10. Production checklist

- [ ] Replace the development `SECRET_KEY` with a strong private value.
- [ ] Set `DEBUG=False`.
- [ ] Set `ALLOWED_HOSTS` to your actual domain(s).
- [ ] Set `CSRF_TRUSTED_ORIGINS` to your HTTPS origin(s).
- [ ] Run `python manage.py check --deploy`.
- [ ] Configure HTTPS.
- [ ] Confirm static files and uploaded media are served correctly.
- [ ] Test the contact form and admin login.
- [ ] Back up the SQLite database and media folder.
- [ ] Use a strong, unique admin password.

## Troubleshooting

**`No module named django`**: Activate your virtual environment and run `pip install -r requirements.txt`.

**Image upload fails**: Confirm Pillow installed successfully. Check that the `media/` directory is writable.

**Images work locally but not after hosting**: Configure the host's media URL/directory mapping. Do not rely on Django's development media server in production.

**CSS is missing after hosting**: Run `python manage.py collectstatic --noinput` and configure the `/static/` mapping in your host.

**`DisallowedHost`**: Add the exact domain/hostname to `ALLOWED_HOSTS`.

**Contact form redirects but no message appears**: Sign in to Admin and open Contact messages. Check that the form was submitted successfully.

## Notes

- This project uses SQLite only; it does not require PostgreSQL or MySQL.
- Bootstrap 5.3 is loaded from a CDN, so an internet connection is needed for Bootstrap styling unless you later download and serve Bootstrap locally.
- Replace all sample/default profile details with accurate information before sharing the portfolio with recruiters.
- This is a starting production-oriented portfolio, not a managed hosting account. You must create and configure the hosting account and domain yourself.
