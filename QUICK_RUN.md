# ⚡ Quick Run Commands

## Flask Application (Faculty Module)

```bash
# Navigate to Flask directory
cd D:\faculty\automated_faculty

# Install dependencies
pip install -r requirements.txt

# Initialize database
python database/create_tables.py

# Start Flask app
python app.py
```
**Access**: http://localhost:5000

---

## Django Application (Exam Portal)

```bash
# Navigate to Django directory
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Seed faculty data (188 faculty members)
python manage.py seed_faculty

# Create admin user (first time only)
python manage.py createsuperuser

# Start Django server
python manage.py runserver
```
**Access**: http://127.0.0.1:8000

---

## Verify Faculty Seeding

```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python verify_seed.py
```

---

## Admin Login (Django)

- **Username**: `Kgkite`
- **Password**: `Kite@2025`

---

## Faculty Login (After Seeding)

- **Faculty ID**: Use faculty_id from seeded data (e.g., `904753.0`)
- **Password**: `faculty@12345` (default password set by seed_faculty)

