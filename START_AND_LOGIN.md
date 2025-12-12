# 🚀 Start Project & Login Guide

Complete commands to run the project and login credentials for Admin, Faculty, and Student.

---

## ⚡ Quick Start Commands

### Option 1: Automated Script (Recommended)

```powershell
cd D:\faculty\automated_faculty
.\start_all.ps1
```

This starts all services automatically. Wait for the URLs to appear in the terminal.

---

### Option 2: Manual Start (3 Terminals)

**Terminal 1 - Django Backend:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py runserver
```
✅ Running on: http://127.0.0.1:8000

**Terminal 2 - Next.js Frontend:**
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\frontend
npm run dev
```
✅ Running on: http://localhost:3000

**Terminal 3 - Flask (Optional):**
```bash
cd D:\faculty\automated_faculty
python app.py
```
✅ Running on: http://localhost:5000

---

## 🔐 Login Credentials

### 1️⃣ ADMIN LOGIN

**Access URL:** http://localhost:3000/admin/login

**Credentials:**
```
Username: Kgkite
Password: Kite@2025
```

**Alternative:** http://127.0.0.1:8000/admin (Django Admin Panel)

---

### 2️⃣ FACULTY LOGIN

**Access URL:** http://localhost:3000 (Click "Faculty" tab)

**Login Method:** Email/ID + Password

**Credentials:**
```
Email/ID: kannan.rsr@kgkite.ac.in
Password: faculty@12345
```

**OR**

```
Email/ID: 904753.0
Password: faculty@12345
```

**More Faculty Examples:**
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

**Note:** All 188 faculty members use password: `faculty@12345`

---

### 3️⃣ STUDENT LOGIN

**Access URL:** http://localhost:3000 (Click "Student" tab)

**Login Method:** Register Number + Date of Birth

**Available Student Credentials:**

**Student 1:**
```
Register Number: 711724UAM113
Date of Birth: 2002-05-15
Name: John Doe
```

**Student 2:**
```
Register Number: 711724UAM139
Date of Birth: 2002-07-20
Name: Jane Smith
```

**Student 3:**
```
Register Number: 711724UAM101
Date of Birth: 2001-09-10
Name: Robert Johnson
```

**Student 4:**
```
Register Number: 711724UAM118
Date of Birth: 2002-11-25
Name: Emily Davis
```

**Student 5:**
```
Register Number: 711724UAM155
Date of Birth: 2001-03-08
Name: Michael Wilson
```

**Important:** Date format must be `YYYY-MM-DD` (e.g., `2002-05-15`)

---

## 📋 Quick Reference Table

| User Type | URL | Login Method | Example Credentials |
|-----------|-----|--------------|---------------------|
| **Admin** | http://localhost:3000/admin/login | Username + Password | `Kgkite` / `Kite@2025` |
| **Faculty** | http://localhost:3000 | Email/ID + Password | `kannan.rsr@kgkite.ac.in` / `faculty@12345` |
| **Student** | http://localhost:3000 | Register No + DOB | `711724UAM113` / `2002-05-15` |

---

## 🛠️ Setup Commands (If Needed)

### Create Admin User (If doesn't exist):
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py createsuperuser
# Username: Kgkite
# Password: Kite@2025
```

### Seed Faculty Data:
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py seed_faculty
```

### Create Sample Student Data:
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python manage.py init_db
```

### Fix Faculty Passwords:
```bash
cd D:\faculty\automated_faculty\Student_Exam_Management_System\Student_management
python fix_faculty_passwords.py
```

---

## ✅ Verification Checklist

After starting services, verify:

- [ ] Django running on http://127.0.0.1:8000
- [ ] Next.js running on http://localhost:3000
- [ ] Admin login works
- [ ] Faculty login works
- [ ] Student login works

---

## 🎯 Testing All Three Logins

1. **Test Admin:**
   - Go to: http://localhost:3000/admin/login
   - Login: `Kgkite` / `Kite@2025`
   - Should see admin dashboard

2. **Test Faculty:**
   - Go to: http://localhost:3000
   - Click "Faculty" tab
   - Login: `kannan.rsr@kgkite.ac.in` / `faculty@12345`
   - Should see faculty dashboard

3. **Test Student:**
   - Go to: http://localhost:3000
   - Click "Student" tab
   - Login: `711724UAM113` / `2002-05-15`
   - Should see exam details

---

## 📝 Summary

**Start Command:**
```powershell
cd D:\faculty\automated_faculty
.\start_all.ps1
```

**Login URLs:**
- Admin: http://localhost:3000/admin/login
- Faculty: http://localhost:3000 (Faculty tab)
- Student: http://localhost:3000 (Student tab)

**All Credentials:**
- Admin: `Kgkite` / `Kite@2025`
- Faculty: Any email/ID / `faculty@12345`
- Student: Register Number / Date of Birth (YYYY-MM-DD)

---

**Status:** ✅ All credentials verified and ready to use!

