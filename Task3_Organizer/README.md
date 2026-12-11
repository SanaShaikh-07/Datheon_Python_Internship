# Automated File Organizer & Cleanup Utility

A Python automation script that organizes a cluttered folder (like Downloads) by moving files into category subfolders based on their extension.

## Features
- Reads every file in the given folder using os.scandir()
- Uses an extension mapping dictionary (.pdf -> Documents, .jpg -> Images, etc.)
- Creates category folders automatically (Documents, Images, Videos, Archives, Code, Others)
- Moves files using shutil.move()
- Handles naming collisions (report.pdf -> report_1.pdf)
- Handles PermissionError and FileExistsError using try-except
- Prints a formatted summary with total files relocated
- Saves logs in organizer.log

## Files
- organizer.py : main program

## How to Run
1. Install Python 3
2. Run: python organizer.py
3. Enter the full path of the folder you want to organize

## Sample Output
Moved: notes.txt -> Documents/
Moved: photo.jpg -> Images/
Moved: script.py -> Code/
Total files relocated: 6
Files skipped (errors): 0

## Author
Sana Shaikh, BCA Student