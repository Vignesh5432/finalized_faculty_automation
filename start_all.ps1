# Complete Project Startup Script
# Starts Flask, Django, and Next.js frontend

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  STARTING ALL PROJECT COMPONENTS" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Get the script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $scriptDir

# Start Flask Application (Terminal 1)
Write-Host "[1/3] Starting Flask Application on port 5000..." -ForegroundColor Yellow
$flaskDir = Join-Path $projectRoot "automated_faculty"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$flaskDir'; Write-Host 'Flask Application - Port 5000' -ForegroundColor Green; python app.py" -WorkingDirectory $flaskDir

Start-Sleep -Seconds 2

# Start Django Application (Terminal 2)
Write-Host "[2/3] Starting Django Application on port 8000..." -ForegroundColor Yellow
$djangoDir = Join-Path $projectRoot "automated_faculty\Student_Exam_Management_System\Student_management"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$djangoDir'; Write-Host 'Django Application - Port 8000' -ForegroundColor Green; python manage.py runserver" -WorkingDirectory $djangoDir

Start-Sleep -Seconds 2

# Start Next.js Frontend (Terminal 3)
Write-Host "[3/3] Starting Next.js Frontend on port 3000..." -ForegroundColor Yellow
$frontendDir = Join-Path $projectRoot "automated_faculty\Student_Exam_Management_System\frontend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$frontendDir'; Write-Host 'Next.js Frontend - Port 3000' -ForegroundColor Green; npm run dev" -WorkingDirectory $frontendDir

Start-Sleep -Seconds 3

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  ALL SERVICES STARTED SUCCESSFULLY!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Access URLs:" -ForegroundColor Cyan
Write-Host "  Flask App:     http://localhost:5000" -ForegroundColor White
Write-Host "  Django API:    http://127.0.0.1:8000" -ForegroundColor White
Write-Host "  Django Admin:  http://127.0.0.1:8000/admin" -ForegroundColor White
Write-Host "  Next.js UI:    http://localhost:3000" -ForegroundColor White
Write-Host "  Admin Login:   http://localhost:3000/admin/login" -ForegroundColor White
Write-Host ""
Write-Host "Default Credentials:" -ForegroundColor Cyan
Write-Host "  Django Admin - Username: Kgkite, Password: Kite@2025" -ForegroundColor White
Write-Host "  Faculty Login - Use faculty_id / faculty@12345" -ForegroundColor White
Write-Host ""
Write-Host "Press any key to exit this window..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

