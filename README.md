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

## Production settings

Set `DJANGO_SECRET_KEY` to a unique secret, set `DJANGO_DEBUG=false`, and set
`DJANGO_ALLOWED_HOSTS` to a comma-separated list of the site's hostnames before
deployment. Run `python manage.py collectstatic` as part of deployment.

The default database is SQLite for local development. Configure a production
database before deploying a multi-instance service.
