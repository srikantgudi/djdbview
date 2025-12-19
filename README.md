# djdbview

## Django DB view Demo App

### Developed using PostgreSQL DB. Based on sample `northwind` database.

This app demonstrates how to drill down into customer data and order details using a smooth, AJAX-driven interaction. The focus is on partial page rendering for a dynamic user experience without full page reloads. Perfect for anyone interested in learning how to build interactive UIs in Django!

### Features:

- Dynamic Customer-Order Drilldown: Click to view customer orders and order details without reloading the page.
- AJAX-based Interactions: Fetches data asynchronously, only loading what's needed.
- Django ORM: Efficient handling of related models (Customer, Order, OrderDetails).
- Vanilla JavaScript: Simple and clean JS for client-side interaction, without heavy libraries.

### Tech Stack:

- Backend: Django (Python)
- Frontend: Vanilla JavaScript for smooth interactivity
- Database: PostgreSQL
- AJAX: Dynamic loading of orders and order details

### Create models:

```python manage.py inspectdb > djdbapp/models.py```

### Update the Database Settings:

```
Open settings.py and configure the DATABASES setting to use PostgreSQL:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': '<your db name>',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Run the app:

```python manage.py runserver```

### Sample Database Source

An sql source of the northwind database included in `db_source` folder to enable you to create the database.

#### Create database

- Create the database (current app uses `northwind` as the name)

#### Import SQL dump

- Import the SQL Dump as `\i <path_to_db_source>/northwind.sql`

#### Update `settings.py`

- Update the `settings.py` with the appropriate credentials
