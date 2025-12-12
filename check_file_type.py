import os
import zipfile
import pandas as pd
import sys

def check_file(path, f_out):
    f_out.write(f"--- Checking {path} ---\n")
    if not os.path.exists(path):
        f_out.write("File not found.\n")
        return

    # Check if it's a zip file
    if zipfile.is_zipfile(path):
        f_out.write(f"[{path}] is a ZIP file (or XLSX/DOCX).\n")
        try:
            df = pd.read_excel(path)
            f_out.write("Successfully read as Excel.\n")
            f_out.write(f"Columns: {list(df.columns)}\n")
            f_out.write(f"First row: {df.iloc[0].to_dict()}\n")
        except Exception as e:
            f_out.write(f"Failed to read as Excel: {e}\n")
            try:
                with zipfile.ZipFile(path, 'r') as z:
                    f_out.write(f"Zip contents: {z.namelist()}\n")
            except Exception as ze:
                f_out.write(f"Failed to list zip contents: {ze}\n")
    else:
        f_out.write(f"[{path}] is NOT a zip file.\n")
        try:
            df = pd.read_csv(path)
            f_out.write("Successfully read as CSV.\n")
            f_out.write(f"Columns: {list(df.columns)}\n")
            f_out.write(f"First row: {df.iloc[0].to_dict()}\n")
        except Exception as e:
            f_out.write(f"Failed to read as CSV: {e}\n")

if __name__ == "__main__":
    with open("d:/faculty/automated_faculty/debug_output.txt", "w") as f_out:
        check_file(r"d:\faculty\automated_faculty\data\faculty.csv", f_out)
        check_file(r"d:\faculty\automated_faculty\database\faculty_data.xlsx", f_out)
