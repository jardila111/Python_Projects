import os
import shutil
import platform


def find_and_copy_pdfs():
    # 1. Identify the Downloads folder dynamically
    # This finds the user's home directory (e.g., C:\Users\YourName)
    home_dir = os.path.expanduser("~")
    downloads_path = os.path.join(home_dir, "Downloads")

    # Define the new folder path
    target_folder_name = "Statistic_PDFs"
    destination_dir = os.path.join(downloads_path, target_folder_name)

    # 2. Create the destination folder
    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)
        print(f"Created folder: {destination_dir}")
    else:
        print(f"Folder already exists: {destination_dir}")

    # 3. Set the search location
    # 'C:\\' searches the whole drive.
    # To speed this up, you can change this to 'home_dir' to only search your user files.
    search_root = "C:\\"

    print(f"--- Starting search in {search_root} ---")
    print("Scanning for .pdf files with 'statistic' in the name...")
    print("(This may take several minutes depending on your drive size)")

    files_copied = 0

    # 4. Walk through the directory tree
    for root, dirs, files in os.walk(search_root):
        for filename in files:
            # Check for pdf extension and keyword (case-insensitive)
            if filename.lower().endswith(".pdf") and "statistic" in filename.lower():

                source_file = os.path.join(root, filename)
                destination_file = os.path.join(destination_dir, filename)

                # 5. Handle Duplicate Filenames
                # If a file with the same name already exists in the target folder,
                # we append a number to the new copy (e.g., report_1.pdf)
                if os.path.exists(destination_file):
                    base, extension = os.path.splitext(filename)
                    counter = 1
                    while os.path.exists(os.path.join(destination_dir, f"{base}_{counter}{extension}")):
                        counter += 1
                    destination_file = os.path.join(destination_dir, f"{base}_{counter}{extension}")

                # 6. Attempt to copy
                try:
                    shutil.copy2(source_file, destination_file)
                    print(f"Copied: {filename}")
                    files_copied += 1
                except PermissionError:
                    # Windows prevents access to certain system folders; we skip them silently.
                    continue
                except Exception as e:
                    print(f"Error copying {filename}: {e}")

    print("-" * 30)
    print(f"Process Complete. Copied {files_copied} files.")
    print(f"Check your folder here: {destination_dir}")


if __name__ == "__main__":
    # Check if running on Windows
    if platform.system() != "Windows":
        print("Warning: This script is optimized for Windows paths.")

    find_and_copy_pdfs()