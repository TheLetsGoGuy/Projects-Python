import os
import shutil
from datetime import datetime

DOWNLOADS_DIR = os.path.expanduser("~/Downloads/sender")
DESTINATION_DIR = os.path.expanduser("~/Downloads/receiver/Organized_Files")

FILE_TYPES = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Documents": [".doc", ".docx", ".txt"],
    "Archives": [".zip", ".rar", ".7z"]
}

def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_files():
    now = datetime.now()
    month_folder = now.strftime("%Y-%m")
    
    for filename in os.listdir(DOWNLOADS_DIR):
        file_path = os.path.join(DOWNLOADS_DIR, filename)
        
        if os.path.isfile(file_path):
            _, ext = os.path.splitext(filename)
            category = get_category(ext)
            target_dir = os.path.join(DESTINATION_DIR, category, month_folder)

            os.makedirs(target_dir, exist_ok=True)
            try:
                shutil.move(file_path, os.path.join(target_dir, filename))
                print(f"Moved: {filename} -> {target_dir}")
            except PermissionError:
                print(f"Skipped (in use): {filename}")
            except Exception as e:
                print(f"Error moving {filename}: {e}")

if __name__ == "__main__":
    organize_files()