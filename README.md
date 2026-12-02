# np-Smart-File-Organizer
Smart File Organizer 📂

Smart File Organizer is a Python-based project designed to automatically organize files into separate folders based on their file extensions. It helps users keep their directories clean, organized, and easy to navigate without manually sorting files.

🚀 Project Overview

The program scans a user-created "Test_Folder", identifies the extensions of available files, and automatically moves them into their respective category folders.

For example, images are moved into the Images folder, documents into Documents, audio files into Audio, and videos into Videos.

The project uses Python's built-in libraries to handle file operations and directory management efficiently.

✨ Features

- Automatic File Scanning: Scans the specified test folder and retrieves available files.
- Extension Detection: Identifies file extensions using Python.
- File Categorization: Organizes files into different categories.
- Automatic Folder Creation: Creates category folders if they do not already exist.
- File Movement: Moves files to their respective folders automatically.
- Empty Folder Handling: Detects when the source folder contains no files and displays an appropriate message.
- Duplicate File Detection: Checks whether a file with the same name already exists in the destination folder.
- Source Validation: Checks whether the source file exists before attempting to move it.

📁 File Categories

The organizer supports the following categories:

- Images
- Documents
- Audio
- Videos
- Programming Languages
- Archives
- Others

🛠️ Technologies Used

- Python 3
- "os" – Directory scanning and folder operations.
- "pathlib" – File and directory path handling.
- "shutil" – Moving files between directories.

⚙️ How It Works

1. Create a folder named "Test_Folder".
2. Add the files you want to organize.
3. Run the Python program.
4. The program scans the folder and identifies file extensions.
5. It creates category folders automatically.
6. Files are moved into their respective folders.
7. The source folder becomes empty after successful organization.

▶️ How to Run

git clone np-Smart-File-Organizer
cd Smart-File-Organizer
python main.py

🎯 Project Objective
This project was developed to improve practical Python programming skills, understand file handling, work with built-in modules, and implement real-world automation using Python.

👨‍💻 Author

Developed as a Python practice project to strengthen programming and problem-solving skills.
This project was developed to improve practical Python programming skills, understand file handling, work with built-in modules, and implement real-world automation using Python.

👨‍💻 Author

Developed as a Python practice project to strengthen programming and problem-solving skills.
