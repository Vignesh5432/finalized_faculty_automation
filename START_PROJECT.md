# 🚀 Complete Project Startup Guide

This project has **3 main components** that can run together or independently.

---

## 📦 Project Components

1. **Flask Application** (Faculty Module) - Port 5000
2. **Django Application** (Exam Portal Backend) - Port 8000  
3. **Next.js Frontend** (React UI) - Port 3000

---

## ⚡ Quick Start (All Components)

### Prerequisites
- Python 3.8+
- Node.js 16+ and npm
- MySQL (for Django, optional - uses SQLite by default)

---

## 🔧 Initial Setup (One-Time)

### Step 1: Setup Flask Application

```bash
# Navigate to Flask directory
cd D:\faculty\automated_faculty

# Install Python dependencies
pip install -r requirements.txt

# Initialize database
python database/create_tables.py
```

### Step 2: Setup Django Application

```bash
# Navigate to Django directory
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management

# Install Python dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Seed faculty data (188 faculty members)
python manage.py seed_faculty

# Create admin user (first time only)
python manage.py createsuperuser
# Username: Kgkite
# Password: Kite@2025
```

### Step 3: Setup Next.js Frontend

```bash
# Navigate to frontend directory
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend

# Install Node.js dependencies
npm install
```

---

## ▶️ Running All Components

### Option 1: Using PowerShell Script (Recommended for Windows)

```powershell
# Navigate to Student_Exam_Management_System directory
cd D:\faculty\automated_faculty\Student_Exam_Management_System

# Run the startup script (starts Django + Next.js)
.\start_project.ps1

# Then manually start Flask in another terminal
cd D:\faculty\automated_faculty
python app.py
```

### Option 2: Manual Start (All Terminals)

**Terminal 1 - Flask Application:**
```bash
cd D:\faculty\automated_faculty
python app.py
```
✅ Running on: http://localhost:5000

**Terminal 2 - Django Application:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py runserver
```
✅ Running on: http://127.0.0.1:8000

**Terminal 3 - Next.js Frontend:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
npm run dev
```
✅ Running on: http://localhost:3000

---

## 📋 Complete Setup & Run Commands (Copy-Paste Ready)

### For Windows PowerShell:

```powershell
# ============================================
# COMPLETE PROJECT SETUP & RUN COMMANDS
# ============================================

# 1. Setup Flask Application
cd D:\faculty\automated_faculty
pip install -r requirements.txt
python database/create_tables.py

# 2. Setup Django Application  
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_faculty

# 3. Setup Next.js Frontend
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
npm install

# 4. Verify Faculty Seeding
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python verify_seed.py

# ============================================
# START ALL SERVICES (Run in separate terminals)
# ============================================

# Terminal 1: Flask (Port 5000)
cd D:\faculty\automated_faculty
python app.py

# Terminal 2: Django (Port 8000)
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py runserver

# Terminal 3: Next.js (Port 3000)
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
npm run dev
```

---

## 🌐 Access URLs

After starting all services:

| Component | URL | Description |
|-----------|-----|-------------|
| **Flask App** | http://localhost:5000 | Faculty Module |
| **Django API** | http://127.0.0.1:8000 | Exam Portal Backend |
| **Django Admin** | http://127.0.0.1:8000/admin | Django Admin Panel |
| **Next.js Frontend** | http://localhost:3000 | React UI |
| **Admin Login** | http://localhost:3000/admin/login | Frontend Admin |

---

## 🔐 Default Credentials

### Django Admin
- **Username**: `Kgkite`
- **Password**: `Kite@2025`

### Faculty Login (After Seeding)
- **Faculty ID**: Use any faculty_id from seeded data (e.g., `904753.0`)
- **Password**: `faculty@12345` (default password)

### Student Login (Django)
- **Register Number**: `KGK2024001` (if sample data loaded)
- **Date of Birth**: `2002-05-15` (if sample data loaded)

---

## 🔄 Running Individual Components

### Only Flask Application
```bash
cd D:\faculty\automated_faculty
python app.py
```

### Only Django Application
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py runserver
```

### Only Next.js Frontend
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
npm run dev
```

---

## ✅ Verification Commands

### Verify Faculty Seeding
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python verify_seed.py
```

### Check Flask Database
```bash
cd D:\faculty\automated_faculty
python test_db.py
```

### Check Flask Logging
```bash
cd D:\faculty\automated_faculty
python test_faculty_logger.py
```

---

## 🛠️ Troubleshooting

### Port Already in Use

**Flask (Port 5000):**
```python
# Edit app.py, change:
app.run(debug=True, port=5001)
```

**Django (Port 8000):**
```bash
python manage.py runserver 8001
```

**Next.js (Port 3000):**
```bash
npm run dev -- -p 3001
```

### Database Issues

**Reset Django Database:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
del db.sqlite3
python manage.py migrate
python manage.py seed_faculty
```

**Reset Flask Database:**
```bash
cd D:\faculty\automated_faculty
python database/create_tables.py
```

### Module Not Found Errors

**Python:**
```bash
pip install --upgrade -r requirements.txt
```

**Node.js:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
rm -rf node_modules package-lock.json
npm install
```

---

## 📝 Quick Reference

| Command | Purpose | Location |
|---------|---------|----------|
| `python app.py` | Start Flask | `automated_faculty/` |
| `python manage.py runserver` | Start Django | `Student_management/` |
| `npm run dev` | Start Next.js | `frontend/` |
| `python manage.py seed_faculty` | Seed faculty | `Student_management/` |
| `python verify_seed.py` | Verify seeding | `Student_management/` |

---

## 🎯 Recommended Startup Order

1. **Django Backend** (needed by frontend)
2. **Next.js Frontend** (depends on Django)
3. **Flask App** (independent, can run anytime)

---

## 📞 Support

- **Flask Issues**: Check `automated_faculty/QUICK_START.md`
- **Django Issues**: Check `Student_management/README.md`
- **Frontend Issues**: Check `frontend/README.md`
- **Seeding Issues**: Run `verify_seed.py`

---

**Last Updated**: Based on verified seed_faculty implementation  
**Status**: ✅ All components tested and verified

