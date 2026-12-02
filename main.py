import os
import shutil
from pathlib import Path
files = os.listdir("test_folder")
print(files)
if not files:
    print("No files found in the folder!\n Folder is empty.")
else:
    for file in files:
        name,extension= os.path.splitext(file)
        print(file)
        print(name)
        print(extension)
        extension = extension.lower()

        if extension in [".jpg",".png",".jpeg"]:
            print("Image")
            path = Path("test_folder")/file
            destination = Path("Images")/file
            os.makedirs("Images",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Images successfully")
            print("------------------------------------------")

        elif extension in [".pdf",".docx",".txt"]:
            print("Document")
            path = Path("test_folder")/file
            destination = Path("Documents")/file
            os.makedirs("Documents",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Documents successfully")
            print("------------------------------------------")

        elif extension in [".mp3",".wav"]:
            print("Audio")
            path = Path("test_folder")/file
            destination = Path("Audios")/file
            os.makedirs("Audios",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Audios successfully")
            print("------------------------------------------")

        elif extension in [".mp4",".mkv"]:
            print("Video")
            path = Path("test_folder")/file
            destination = Path("Videos")/file
            os.makedirs("Videos",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Videos successfully")
            print("------------------------------------------")

        elif extension in [".py",".cpp",".java",".js",".html",".css"]:
            print("Code")
            path = Path("test_folder")/file
            destination = Path("Programming_languages")/file
            os.makedirs("Programming_languages",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Programming_languages successfully")
            print("------------------------------------------")

        elif extension in [".zip",".rar",".7z"]:
            print("Archives")
            path = Path("test_folder")/file
            destination = Path("Archives")/file
            os.makedirs("Archives",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Archives successfully")
            print("------------------------------------------")

        else:
            print ("Other")
            path = Path("test_folder")/file
            destination = Path("Others")/file
            os.makedirs("Others",exist_ok=True)
            if destination.exists():
                print(f"{file} already exists in Images")
            else:
                shutil.move(path,destination)
                print(f"{file} move to Others successfully")
            print("------------------------------------------")