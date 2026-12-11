# Task 3: Automated File Organizer & Cleanup Utility
# This program checks every file in a folder, finds its extension,
# and moves it into a category subfolder (Documents, Images, Videos...).

import os                  # to read folders and create subfolders
import shutil              # to move files
import logging             # to print and save log messages

# ---------- Logging setup ----------
# Messages will be shown on screen AND saved in organizer.log
script_folder = os.path.dirname(os.path.abspath(__file__))
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(script_folder, "organizer.log")),
        logging.StreamHandler(),
    ],
)

# ---------- Extension mapping dictionary ----------
# key = file extension, value = category folder name
EXTENSION_MAP = {
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents",
    ".txt": "Documents", ".xlsx": "Documents", ".pptx": "Documents",
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
    ".mp4": "Videos", ".mkv": "Videos", ".avi": "Videos", ".mov": "Videos",
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives",
    ".py": "Code", ".java": "Code", ".html": "Code", ".css": "Code",
    ".js": "Code", ".cpp": "Code", ".c": "Code",
}


# ---------- Function 1: handle same-name files ----------
def get_unique_path(destination):
    # If "report.pdf" already exists, create "report_1.pdf", "report_2.pdf"...
    if not os.path.exists(destination):
        return destination
    name, ext = os.path.splitext(destination)
    counter = 1
    while os.path.exists(f"{name}_{counter}{ext}"):
        counter += 1
    return f"{name}_{counter}{ext}"


# ---------- Function 2: organize the folder ----------
def organize(folder):
    moved = 0                      # files moved successfully
    skipped = 0                    # files that failed
    category_count = {}            # how many files moved to each category

    # os.scandir() reads everything inside the folder
    with os.scandir(folder) as entries:
        for entry in entries:
            if not entry.is_file():            # ignore subfolders
                continue

            # Find the extension, e.g. "photo.JPG" -> ".jpg"
            extension = os.path.splitext(entry.name)[1].lower()
            category = EXTENSION_MAP.get(extension, "Others")

            # Create the category folder if it does not exist
            category_folder = os.path.join(folder, category)
            os.makedirs(category_folder, exist_ok=True)

            # Decide the final path (handles naming collisions)
            destination = get_unique_path(os.path.join(category_folder, entry.name))

            # Move the file. try-except catches errors without stopping the program
            try:
                shutil.move(entry.path, destination)
                logging.info(f"Moved: {entry.name}  ->  {category}/")
                moved += 1
                category_count[category] = category_count.get(category, 0) + 1
            except PermissionError:
                logging.error(f"Permission denied: {entry.name}")
                skipped += 1
            except FileExistsError:
                logging.error(f"File already exists: {entry.name}")
                skipped += 1
            except Exception as error:
                logging.error(f"Could not move {entry.name}: {error}")
                skipped += 1

    return moved, skipped, category_count


# ---------- Function 3: print the summary ----------
def print_summary(moved, skipped, category_count):
    print("\n" + "=" * 40)
    print("      EXECUTION SUMMARY")
    print("=" * 40)
    for category, count in category_count.items():
        print(f"{category:<12}: {count} file(s)")
    print("-" * 40)
    print(f"Total files relocated : {moved}")
    print(f"Files skipped (errors): {skipped}")
    print("=" * 40)


# ---------- Main program ----------
def main():
    print("=== Automated File Organizer ===")
    folder = input("Enter the folder path to organize: ").strip().strip('"')

    if not os.path.isdir(folder):
        logging.error("Folder not found. Please check the path.")
        return

    logging.info(f"Started organizing: {folder}")
    moved, skipped, category_count = organize(folder)
    print_summary(moved, skipped, category_count)
    logging.info("Organizing finished.")


main()