import subprocess
import sys
import sqlite3
import os

def run_script(name):
    print(f"--- Running {name} ---")
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run([sys.executable, name], capture_output=True, text=True, env=env, encoding='utf-8')
    print(result.stdout)
    if result.returncode != 0:
        print(f"ERROR running {name}:\n{result.stderr}")
        return False
    return True

def verify_assignments():
    print("--- Verifying Assignments ---")
    conn = sqlite3.connect('database/exam_management.db')
    c = conn.cursor()
    c.execute('SELECT count(*) FROM faculty_assignments')
    count = c.fetchone()[0]
    print(f"Total assignments: {count}")
    conn.close()

def verify_availability():
    conn = sqlite3.connect('database/exam_management.db')
    c = conn.cursor()
    c.execute('SELECT count(*) FROM faculty_availability')
    count = c.fetchone()[0]
    conn.close()
    return count

with open("fix_log_2.txt", "w", encoding='utf-8') as f:
    sys.stdout = f
    sys.stderr = f
    
    avail_count = verify_availability()
    print(f"Current availability records: {avail_count}")
    
    if avail_count == 0:
        print("Availability is empty. Running seed_availability.py...")
        if not run_script("seed_availability.py"):
            sys.exit(1)
            
    print("Running allocate_single_hall.py...")
    if run_script("allocate_single_hall.py"):
        verify_assignments()
