import pandas as pd
import os

def check_csv(path):
    print(f"--- Checking {path} ---")
    if not os.path.exists(path):
        print("File not found.")
        return
    try:
        df = pd.read_csv(path)
        print("Columns:", list(df.columns))
        print("First row:", df.iloc[0].to_dict())
    except Exception as e:
        print(f"Error reading CSV: {e}")

def check_excel(path):
    print(f"--- Checking {path} ---")
    if not os.path.exists(path):
        print("File not found.")
        return
    try:
        df = pd.read_excel(path)
        print("Columns:", list(df.columns))
        print("First row:", df.iloc[0].to_dict())
    except Exception as e:
        print(f"Error reading Excel: {e}")

if __name__ == "__main__":
    check_csv("d:/faculty/automated_faculty/data/faculty.csv")
    check_excel("d:/faculty/automated_faculty/database/faculty_data.xlsx")
