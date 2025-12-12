import sqlite3
import sys

def check_db():
    try:
        conn = sqlite3.connect('database/exam_management.db')
        c = conn.cursor()
        
        print("--- ASSIGNMENTS ---")
        c.execute('SELECT * FROM faculty_assignments')
        rows = c.fetchall()
        print(f"Total rows: {len(rows)}")
        for r in rows:
            print(r)
            
        print("\n--- HALLS ---")
        c.execute('SELECT hall_id, hall_number, is_available FROM halls')
        halls = c.fetchall()
        for h in halls:
            print(h)
    except Exception as e:
        print(e)
    finally:
        if conn: conn.close()

if __name__ == "__main__":
    with open("db_check.log", "w", encoding='utf-8') as f:
        sys.stdout = f
        check_db()
