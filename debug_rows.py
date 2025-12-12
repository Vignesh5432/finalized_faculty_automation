import pandas as pd
import sys

def check_rows(path, f_out):
    f_out.write(f"--- Checking {path} ---\n")
    try:
        # Read without header to see all rows as data
        df = pd.read_excel(path, header=None)
        f_out.write(df.head(10).to_string())
    except Exception as e:
        f_out.write(f"Error: {e}\n")

if __name__ == "__main__":
    with open("d:/faculty/automated_faculty/debug_rows_out.txt", "w") as f_out:
        check_rows(r"d:\faculty\automated_faculty\database\faculty_data.xlsx", f_out)
