# Amazing Mealz

Amazing Mealz is a Django-powered food shop website with a product catalogue,
customer registration and sign-in, order history, saved items, and account
settings.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ to view the shop.

## Deploy to PythonAnywhere

The project is configured for PythonAnywhere's manual Django deployment
workflow. PythonAnywhere's current `innit` image supports Python 3.13, which is
suitable for the Django version installed from `requirements.txt`.

1. In a PythonAnywhere Bash console, clone the GitHub repository and install
   the application dependencies:

   ```bash
   git clone https://github.com/tatahtatahjude-ctrl/business-.git
   cd business-
   mkvirtualenv --python=/usr/bin/python3.13 amazingmealz-venv
   pip install -r requirements.txt
   ```

2. Create a private `.env` file in the project directory. Generate a secret
   with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`,
   then put it in `.env` with the following settings. Replace
   `<username>` with your PythonAnywhere username and use your actual custom
   domain instead if you have one:

   ```dotenv
   DJANGO_SECRET_KEY=<generated-secret>
   DJANGO_DEBUG=false
   DJANGO_ALLOWED_HOSTS=<username>.pythonanywhere.com
   ```

   Restrict access to the file with `chmod 600 .env`. Do not commit `.env` or
   share its secret.

3. Prepare the database and static files:

   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   python manage.py createsuperuser
   ```

4. In the PythonAnywhere **Web** tab, create a **Manual Configuration** web app
   using Python 3.13. Set both **Source code** and **Working directory** to
   `/home/<username>/business-`, and set the virtualenv to
   `/home/<username>/.virtualenvs/amazingmealz-venv`.

5. Edit the WSGI file linked from the Web tab. Replace its contents with the
   following, substituting your PythonAnywhere username:

   ```python
   import os
   import sys

   project_path = "/home/<username>/business-"
   if project_path not in sys.path:
       sys.path.insert(0, project_path)

   os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

   from django.core.wsgi import get_wsgi_application

   application = get_wsgi_application()
   ```

6. In the Web tab's **Static files** section, add a mapping from `/static/` to
   `/home/<username>/business-/staticfiles`. Save the configuration and reload
   the web app.

To publish later changes, run `git pull`, `pip install -r requirements.txt`,
`python manage.py migrate`, and `python manage.py collectstatic --noinput` in
the project directory, then reload the web app from the Web tab.

The database uses SQLite, which is suitable for a single PythonAnywhere
instance. Back up `db.sqlite3` regularly.

For platform-specific details, see PythonAnywhere's guides to
[deploying an existing Django project](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)
and [configuring Django static files](https://help.pythonanywhere.com/pages/DjangoStaticFiles/).
