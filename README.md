# Golden Spoon — Django restaurant project

A small server-rendered restaurant website built with Django, SQLite, Django templates, and Bootstrap 5. It has exactly four custom apps: `accounts`, `menu`, `reservations`, and `dashboard`.

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_menu
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Create a customer account from **Join us**. New public accounts are customers; only a superuser or staff account can open the staff dashboard at `/dashboard/`.

To add or edit sample dishes and categories, sign in as staff and use **Dashboard → Manage menu**. Manage reservations from the dashboard. The Django admin is also available at `/admin/`.

## Apps and data relationships

- `accounts`: uses Django's built-in `User`, login, logout, and a simple public registration form.
- `menu`: `Category` has many `MenuItem` records. A menu item belongs to one category; categories with dishes cannot be deleted until those dishes are reassigned or removed.
- `reservations`: `Reservation` belongs to one Django user. Customers see and change only their own bookings; staff manage all bookings in the dashboard.
- `dashboard`: staff-only counts, upcoming reservations, and links to management pages.

Reservation forms reject dates before today, party sizes outside 1–12, and times outside 11:00–22:00.

## Checks

```powershell
python manage.py test
python manage.py check
```

The sample menu is data only; it does not create a shared demo account or password. Register a customer account and create a superuser locally for the demonstration.
