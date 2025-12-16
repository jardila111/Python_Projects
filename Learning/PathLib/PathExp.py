# from pathlib import Path
#
# current_folder = Path.cwd()
#
# file_path = current_folder / "test.txt"
#
# print(f"Looking for the folder at: {current_folder}")
#
# if file_path.exists():
#     print(f"the file exists!!!")

from pathlib import Path

# 1. Define where to start searching
# Path.home() is usually the safest place to start (e.g., C:\Users\Name)
search_path = Path.home()

# 2. Define the search pattern
# The '*' are wildcards. This finds anything containing "vacation"
# e.g., "vacation_photos.zip", "my_vacation.txt"
file_name = input("please enter the file name you are looking for: ")# python
from pathlib import Path
import subprocess
import os

search_path = Path.home()
file_name = input("please enter the file name you are looking for: ")
print(f"Searching for '{file_name}' in {search_path}...")

try:
    found_any = False
    for file_path in search_path.rglob(file_name):
        found_any = True
        print(f"Found: {file_path}")

        open_choice = input("Open containing folder and select this file? [y/N]: ").strip().lower()
        if open_choice == "y":
            try:
                # Preferred on Windows: open Explorer and select the file
                subprocess.run(["explorer", "/select,", str(file_path)], check=False)
            except Exception:
                # Fallback: open the parent folder
                try:
                    os.startfile(str(file_path.parent))
                except Exception as e:
                    print(f"Failed to open folder: {e}")

        # Optionally stop after first match
        if input("Stop searching after this match? [Y/n]: ").strip().lower() != "n":
            break

    if not found_any:
        print("No matches found.")

except KeyboardInterrupt:
    print("\nSearch stopped by user.")
except PermissionError:
    print("Skipped a folder due to permission restrictions.")

print(f"Searching for '{file_name}' in {search_path}...")

# 3. Use rglob (Recursive Glob) to search all subfolders
try:
    for file_path in search_path.rglob(file_name):
        print(f"Found: {file_path}")

except KeyboardInterrupt:
    print("\nSearch stopped by user.")
except PermissionError:
    print("Skipped a folder due to permission restrictions.")