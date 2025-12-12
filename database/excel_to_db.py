import pandas as pd
from db_connect import get_db_connection   # SQLite connection

# ✅ Excel File Name
import pandas as pd
from db_connect import get_db_connection   # SQLite connection

# ✅ Excel File Name
excel_file = "data/faculty.xlsx"

# ✅ Read Excel
# Header is at 3rd row (index 2)
df = pd.read_excel(excel_file, header=2)

conn = get_db_connection()
cursor = conn.cursor()

for index, row in df.iterrows():
    # Helper to clean strings, fallback to empty
    def clean(val):
        s = str(val).strip()
        return s if s != 'nan' else ''

    # Map new columns (S.NO, EMP CODE, NAME, GENDER, DEPT, DESIGNATION, DOJ, MOBILE NUMBER, KITE MAIL ID)
    emp_code = clean(row.get('EMP CODE'))
    if not emp_code:
        continue # Skip header rows or empty rows

    faculty_name = clean(row.get('NAME'))
    dept = clean(row.get('DEPT'))
    faculty_id_excel = emp_code
    designation = clean(row.get('DESIGNATION'))
    email = clean(row.get('KITE MAIL ID'))
    
    # Missing columns default values
    year_handling = '' 
    availability = 'Available'
    password = 'password123' # Default password

    # ✅ FIX: Normalize designation for SQLite CHECK constraint
    designation_map = {
        "hod": "HOD",
        "h.o.d": "HOD",
        "professor": "Professor",
        "assistant professor": "Assistant Professor",
        "asst.prof": "Assistant Professor", # Added new variant
        "asst prof": "Assistant Professor",
        "ap": "Assistant Professor"
    }

    designation_key = designation.lower().replace('.', '') # handle asst.prof -> asstprof if needed, or just match exactly
    # Better normalization:
    desig_lower = designation.lower()
    if 'asst' in desig_lower:
        designation = "Assistant Professor"
    elif 'hod' in desig_lower or 'head' in desig_lower:
        designation = "HOD"
    elif 'professor' in desig_lower and 'assistant' not in desig_lower:
        designation = "Professor"
    else:
        designation = designation_map.get(desig_lower, "Assistant Professor")

    # ✅ Insert into USERS table (SQLite version)
    # Check if user exists first to avoid dupes if re-running
    cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
    existing = cursor.fetchone()
    
    if not existing:
        cursor.execute(
            "INSERT INTO users (email, password, role) VALUES (?, ?, ?)",
            (email, password, "faculty")
        )
        user_id = cursor.lastrowid
    else:
        user_id = existing[0]

    # ✅ Insert into FACULTY table
    try:
        cursor.execute(
            """
            INSERT OR REPLACE INTO faculty 
            (user_id, faculty_name, department, designation, subjects_handled)
            VALUES (?, ?, ?, ?, ?)
            """,
            (user_id, faculty_name, dept, designation, year_handling)
        )
    except Exception as e:
        print(f"Error inserting {faculty_name}: {e}")

conn.commit()
cursor.close()
conn.close()

print("✅ Faculty Excel Data Uploaded Successfully!")
