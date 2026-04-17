# Approval Dashboard Django

Server-rendered Django version of the payment approval dashboard design.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Notes

- The layout is rendered with Django templates.
- The `Default` and `Dark` buttons switch theme and persist it in a cookie.
- Dashboard data is mocked in `dashboard/views.py` to match the React design.
