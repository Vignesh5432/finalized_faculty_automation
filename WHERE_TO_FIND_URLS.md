# 📍 Where to Find Access URLs

This guide shows you **exactly where** you'll see the working project links when you start the services.

---

## 🎯 Quick Answer

**If using the startup script (`start_all.ps1`):**
- ✅ The **original terminal** where you ran the script shows **ALL URLs** in a summary

**If starting manually:**
- ✅ Each terminal shows its own URL when that service starts

---

## 📋 Detailed Explanation

### Option 1: Using Startup Script (`start_all.ps1`)

**Where to look:** The **original terminal window** where you ran the script

**What you'll see:**
```
========================================
  ALL SERVICES STARTED SUCCESSFULLY!
========================================

Access URLs:
  Flask App:     http://localhost:5000
  Django API:    http://127.0.0.1:8000
  Django Admin:  http://127.0.0.1:8000/admin
  Next.js UI:    http://localhost:3000
  Admin Login:   http://localhost:3000/admin/login
```

**Command:**
```powershell
cd D:\faculty\automated_faculty
.\start_all.ps1
```

---

### Option 2: Starting Manually (3 Terminals)

#### **Terminal 1 - Flask Application**

**What you'll see:**
```
Flask Application - Port 5000
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server...
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

**👉 Main URL:** `http://localhost:5000` or `http://127.0.0.1:5000`

---

#### **Terminal 2 - Django Application**

**What you'll see:**
```
Django Application - Port 8000
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
Django version X.X.X, using settings 'exam_portal.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

**👉 Main URLs:** 
- API: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin`

---

#### **Terminal 3 - Next.js Frontend**

**What you'll see:**
```
Next.js Frontend - Port 3000
▲ Next.js 16.0.7
- Local:        http://localhost:3000
- Network:      http://192.168.x.x:3000

✓ Ready in X.XXs
```

**👉 Main URL:** `http://localhost:3000`

---

## 🎯 Main Working Project Link

**For the complete working project, use:**

### **Frontend (Full UI):**
```
http://localhost:3000
```
This is your **main working project link** - it connects to Django backend automatically.

### **Admin Login:**
```
http://localhost:3000/admin/login
```

---

## 📝 Summary Table

| Service | Terminal Output Location | URL Shown |
|---------|-------------------------|-----------|
| **Startup Script** | Original terminal | ✅ Shows ALL URLs |
| **Flask** | Flask terminal window | `http://localhost:5000` |
| **Django** | Django terminal window | `http://127.0.0.1:8000/` |
| **Next.js** | Frontend terminal window | `http://localhost:3000` |

---

## ✅ Recommended: Use Startup Script

**Easiest way to see all URLs:**

```powershell
cd D:\faculty\automated_faculty
.\start_all.ps1
```

The script will:
1. Open 3 separate windows for each service
2. Show **ALL URLs** in the original terminal window
3. Display default login credentials

---

## 🔍 If You Don't See URLs

### Check if services started:

1. **Flask**: Look for "Running on http://..." in Flask terminal
2. **Django**: Look for "Starting development server at http://..." in Django terminal  
3. **Next.js**: Look for "Local: http://localhost:3000" in Frontend terminal

### If no output, check for errors:
- Missing dependencies
- Port conflicts
- Database connection issues

---

## 🎯 Quick Access Reference

Once services are running, bookmark these:

- 🌐 **Main Project**: http://localhost:3000
- 👨‍💼 **Admin Panel**: http://127.0.0.1:8000/admin
- 🔧 **Django API**: http://127.0.0.1:8000
- 👥 **Flask Faculty**: http://localhost:5000

---

**Pro Tip:** Keep the terminal windows open - they show the URLs and also display any errors if something goes wrong!

