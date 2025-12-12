"""
Allocates faculty specifically to Hall H01 for ALL available exam dates.
Ensures H01 is fully booked (Morning + Evening) for every date.
"""
import sqlite3
import random

DB = 'database/exam_management.db'

# Target Hall
TARGET_HALL_NUMBER = 'H01'

conn = sqlite3.connect(DB)
c = conn.cursor()

# 1. Get Hall ID
c.execute('SELECT hall_id FROM halls WHERE hall_number = ?', (TARGET_HALL_NUMBER,))
row = c.fetchone()
if not row:
    print(f"Error: Hall {TARGET_HALL_NUMBER} not found!")
    conn.close()
    exit()
hall_id = row[0]
print(f"Target Hall: {TARGET_HALL_NUMBER} (ID: {hall_id})")

# 2. Get All Exam Dates
c.execute('SELECT DISTINCT exam_date FROM faculty_availability ORDER BY exam_date')
exam_dates = [r[0] for r in c.fetchall()]
print(f"Found {len(exam_dates)} exam dates: {exam_dates}")

# 3. Get Eligible Faculty (Not HODs)
HOD_DESIGNATIONS = ('HOD', 'Head', 'Head of Department')
c.execute('''
    SELECT faculty_id, faculty_name 
    FROM faculty 
    WHERE designation NOT IN (?, ?, ?)
''', HOD_DESIGNATIONS)
faculty_list = c.fetchall()
print(f"Found {len(faculty_list)} eligible faculty")

# 4. Clear assignments for this hall ONLY
c.execute('DELETE FROM faculty_assignments WHERE hall_id = ?', (hall_id,))
conn.commit()
print(f"Cleared existing assignments for {TARGET_HALL_NUMBER}")

# 5. Assign
assignments = 0
SESSIONS = ['Morning', 'Evening']
random.shuffle(faculty_list)
fac_idx = 0

for date in exam_dates:
    for session in SESSIONS:
        if fac_idx >= len(faculty_list):
            fac_idx = 0 # Recycle faculty if needed
            
        fid, fname = faculty_list[fac_idx]
        
        # Check availability
        c.execute(
            'SELECT is_available FROM faculty_availability WHERE faculty_id = ? AND exam_date = ?',
            (fid, date)
        )
        avail = c.fetchone()
        
        # Simple retry logic if not available
        attempts = 0
        while (not avail or avail[0] == 0) and attempts < 20:
            fac_idx = (fac_idx + 1) % len(faculty_list)
            fid, fname = faculty_list[fac_idx]
            c.execute(
                'SELECT is_available FROM faculty_availability WHERE faculty_id = ? AND exam_date = ?',
                (fid, date)
            )
            avail = c.fetchone()
            attempts += 1
            
        if avail and avail[0] == 1:
            c.execute(
                'INSERT INTO faculty_assignments (hall_id, faculty_id, faculty_name, exam_date, session) VALUES (?, ?, ?, ?, ?)',
                (hall_id, fid, fname, date, session)
            )
            assignments += 1
            print(f"Assigned {fname} to {date} {session}")
        else:
            print(f"Could not find available faculty for {date} {session}")
            
        fac_idx += 1

conn.commit()
print(f"\n✅ Created {assignments} allocations for {TARGET_HALL_NUMBER}")

# Verify
c.execute('SELECT * FROM faculty_assignments WHERE hall_id = ?', (hall_id,))
rows = c.fetchall()
print(f"Total rows in DB for {TARGET_HALL_NUMBER}: {len(rows)}")

conn.close()
