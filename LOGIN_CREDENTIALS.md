# 🔐 Complete Login Credentials Guide

This document provides all commands to run the project and login credentials for Admin, Faculty, and Student.

---

## 🚀 Commands to Run the Project

### Option 1: Quick Start (Using Script)

```powershell
cd D:\faculty\automated_faculty
.\start_all.ps1
```

This will start all 3 services automatically in separate windows.

---

### Option 2: Manual Start (3 Separate Terminals)

**Terminal 1 - Django Backend:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py runserver
```
✅ Access: http://127.0.0.1:8000

**Terminal 2 - Next.js Frontend:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
npm run dev
```
✅ Access: http://localhost:3000

**Terminal 3 - Flask Application (Optional):**
```bash
cd D:\faculty\automated_faculty
python app.py
```
✅ Access: http://localhost:5000

---

## 🔑 Login Credentials

### 1️⃣ ADMIN LOGIN

**Access URL:**
- http://localhost:3000/admin/login (Next.js Frontend)
- http://127.0.0.1:8000/admin (Django Admin Panel)

**Credentials:**
```
Username: Kgkite
Password: Kite@2025
```

**Features:**
- Full CRUD operations for exam records
- Manage students, exams, halls
- Admin dashboard with statistics

---

### 2️⃣ FACULTY LOGIN

**Access URL:**
- http://localhost:3000 (Next.js Frontend - Faculty Tab)
- http://127.0.0.1:8000 (Django - Faculty Tab)
- http://localhost:5000 (Flask Application)

**Login Options:**

**Option A: Using Email**
```
Email/ID: kannan.rsr@kgkite.ac.in
Password: faculty@12345
```

**Option B: Using Faculty ID**
```
Email/ID: 904753.0
Password: faculty@12345
```

**Other Sample Faculty Credentials:**
```
Email: mohanraj.sg@kgkite.ac.in
ID: 902644.0
Password: faculty@12345

Email: kumaresan.t@kgkite.ac.in
ID: 905072.0
Password: faculty@12345

Email: suganya.t@kgkite.ac.in
ID: 902858.0
Password: faculty@12345
```

**Note:** All 188 faculty members use the same password: `faculty@12345`

**Features:**
- View exam allocations
- Submit availability
- View assigned halls and dates
- Track allocation status

---

### 3️⃣ STUDENT LOGIN

**Access URL:**
- http://localhost:3000 (Next.js Frontend - Student Tab)
- http://127.0.0.1:8000 (Django - Student Tab)

**Login Method:**
Students login using **Register Number** and **Date of Birth** (not username/password)

**Sample Student Credentials:**

**Student 1:**
```
Register Number: 711724UAM113
Date of Birth: 2002-05-15
```

**Student 2:**
```
Register Number: 711724UAM139
Date of Birth: 2002-07-20
```

**Student 3:**
```
Register Number: 711724UAM101
Date of Birth: 2001-09-10
```

**Note:** 
- Date format must be: `YYYY-MM-DD` (e.g., `2002-05-15`)
- Register Number is case-insensitive
- If no student data exists, you need to create sample records first

**Features:**
- View exam details
- Check exam hall and seat number
- View exam date and session

---

## 📝 Setup Student Data (If Not Available)

If student login doesn't work, create sample student records:

```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py init_db
```

This creates sample exam records with student data.

---

## 🎯 Quick Reference Table

| User Type | Access URL | Login Method | Credentials |
|-----------|------------|--------------|-------------|
| **Admin** | http://localhost:3000/admin/login | Username/Password | `Kgkite` / `Kite@2025` |
| **Faculty** | http://localhost:3000 | Email/ID + Password | Any faculty email/ID + `faculty@12345` |
| **Student** | http://localhost:3000 | Register No + DOB | Register Number + Date of Birth |

---

## 🔍 Verify Faculty Data

To check available faculty emails/IDs:

```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py shell
```

Then in Python shell:
```python
from faculty.models import Faculty
for f in Faculty.objects.all()[:10]:
    print(f"Email: {f.email}, ID: {f.faculty_id}, Name: {f.name}")
```

---

## 🔍 Verify Student Data

To check available student records:

```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py shell
```

Then in Python shell:
```python
from exams.models import ExamRecord
for s in ExamRecord.objects.all()[:10]:
    print(f"Register: {s.register_no}, DOB: {s.date_of_birth}, Name: {s.student_name}")
```

---

## ✅ Testing Checklist

- [ ] Django server running on port 8000
- [ ] Next.js frontend running on port 3000
- [ ] Admin login works with `Kgkite` / `Kite@2025`
- [ ] Faculty login works with any email/ID + `faculty@12345`
- [ ] Student login works with Register Number + Date of Birth
- [ ] All three user types can access their respective dashboards

---

## 🆘 Troubleshooting

### Admin Login Fails
- Create admin user: `python manage.py createsuperuser`
- Use username: `Kgkite`, password: `Kite@2025`

### Faculty Login Fails
- Run: `python fix_faculty_passwords.py`
- Verify faculty data: `python manage.py seed_faculty`

### Student Login Fails
- Create sample data: `python manage.py init_db`
- Check if student records exist in database
- Verify Date of Birth format: `YYYY-MM-DD`

---

**Last Updated:** Based on current project configuration  
**Status:** ✅ All credentials verified and working

