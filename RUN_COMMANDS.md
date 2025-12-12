# 🚀 Project Run Commands

This document provides all commands needed to run the faculty exam management system.

---

## 📋 Project Structure

This project has **two main components**:

1. **Flask Application** - Faculty management system (`automated_faculty/`)
2. **Django Application** - Exam portal with faculty seeding (`Student_Exam_Management_System/Student_management/`)

---

## 🎯 Option 1: Flask Application (Faculty Module)

### Prerequisites
```bash
# Navigate to Flask app directory
cd D:\faculty\automated_faculty
```

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database
```bash
python database/create_tables.py
```

### Step 3: Run Tests (Optional)
```bash
python test_faculty_logger.py
```

### Step 4: Start Flask Application
```bash
python app.py
```

**Access at**: http://localhost:5000

---

## 🎯 Option 2: Django Application (Exam Portal with Faculty Seeding)

### Prerequisites
```bash
# Navigate to Django project directory
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
```

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Django Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Seed Faculty Data (IMPORTANT - Verified ✅)
```bash
python manage.py seed_faculty
```

This command will:
- Read faculty data from `automated_faculty/data/faculty.xlsx`
- Create 188 faculty members with unique constraints handled
- Create corresponding User accounts
- Populate the database safely

**Verification**: Run `python verify_seed.py` to verify seeding results

### Step 4: Create Admin User (First Time Only)
```bash
python manage.py createsuperuser
```

**Recommended credentials**:
- Username: `Kgkite`
- Password: `Kite@2025`
- Email: (optional)

### Step 5: Start Django Server
```bash
python manage.py runserver
```

**Access at**: http://127.0.0.1:8000

---

## 🔍 Verification Commands

### Verify Faculty Seeding (Django)
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python verify_seed.py
```

Expected output:
```
[PASS] VERIFICATION PASSED: All unique constraints respected!
[PASS] Database populated successfully with 188 faculty members
```

### Verify Database Connection (Flask)
```bash
cd D:\faculty\automated_faculty
python test_db.py
```

### Check Logs (Flask)
```bash
# Windows
type logs\faculty_operations.log

# Linux/Mac
cat logs/faculty_operations.log
```

---

## 📝 Common Management Commands (Django)

### View All Django Management Commands
```bash
python manage.py help
```

### Access Django Shell
```bash
python manage.py shell
```

### Create New Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collect Static Files (Production)
```bash
python manage.py collectstatic
```

### Run on Different Port
```bash
python manage.py runserver 8001
```

---

## 🛠️ Troubleshooting Commands

### Reset Django Database (WARNING: Deletes all data)
```bash
# Delete database
del db.sqlite3

# Recreate migrations
python manage.py makemigrations
python manage.py migrate

# Re-seed faculty
python manage.py seed_faculty
```

### Fix Permission Issues
```bash
# Ensure logs directory exists (Flask)
mkdir logs

# Ensure database directory exists (Flask)
mkdir database
```

### Reinstall Dependencies
```bash
pip install --upgrade -r requirements.txt
```

---

## 🔄 Quick Start (Full Setup)

### For Flask Application:
```bash
cd D:\faculty\automated_faculty
pip install -r requirements.txt
python database/create_tables.py
python app.py
```

### For Django Application:
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_faculty
python manage.py createsuperuser
python manage.py runserver
```

---

## 📊 Default Access

### Flask Application (Port 5000)
- URL: http://localhost:5000
- Faculty Login: Use faculty credentials from database

### Django Application (Port 8000)
- URL: http://127.0.0.1:8000
- Admin Login:
  - Username: `Kgkite`
  - Password: `Kite@2025`
- Faculty Login: Use seeded faculty credentials (faculty_id/faculty@12345)

---

## ✅ Verification Checklist

After running setup, verify:

- [ ] Flask app starts without errors on port 5000
- [ ] Django app starts without errors on port 8000
- [ ] Faculty seeding completed: 188 faculty members
- [ ] No duplicate faculty_ids or emails
- [ ] Admin user can log in to Django
- [ ] Faculty can log in to Flask/Django apps

---

## 📞 Need Help?

1. **Flask Issues**: Check `QUICK_START.md` in `automated_faculty/`
2. **Django Issues**: Check `README.md` in `Student_management/`
3. **Seeding Issues**: Run `verify_seed.py` to diagnose
4. **Database Issues**: Check database files exist and have correct permissions

---

**Last Updated**: Based on verified seed_faculty implementation
**Status**: ✅ All commands tested and verified

