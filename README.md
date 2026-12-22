# Golden Sticks

A sushi restaurant website built with Django and Bootstrap.

![Golden Sticks homepage](screenshots/golden-sticks-home.png)

## Features

- Browse sushi dishes and categories.
- Create an account and make reservations.
- Manage the menu and reservations as staff.

## Run locally

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_menu
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser.
