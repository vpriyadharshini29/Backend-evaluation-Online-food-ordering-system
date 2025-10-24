
# Online Food Ordering System (Django)

## What this is
A minimal Django project implementing:
- Browse menu & place orders.
- Cart (session-based) + checkout (simulated payment).
- Admin dashboard for restaurants via Django admin.

## How to run (only environment required)
1. Create and activate a virtualenv (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations, create admin user, and start server:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
4. Open http://127.0.0.1:8000/ to browse menu. Admin at http://127.0.0.1:8000/admin/

## Notes
- Payment is simulated (no external gateway) to keep environment-only requirement.
- Uses Bootstrap CDN for quick, attractive UI.
