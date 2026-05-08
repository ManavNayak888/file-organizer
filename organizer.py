from pathlib import Path
import shutil
from config import CATEGORIES


def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize(folder_path):
    folder = Path(folder_path)
    for item in folder.iterdir():
        if item.is_file():
            category = get_category(item.suffix)
            dest_folder = folder/category 
            dest_folder.mkdir(exist_ok=True)
            shutil.move(item, dest_folder/item.name)
            with open("log.txt","a") as log:
                log.write(f"Moved {item.name} --> {category}\n")
    
folder_path = input("Enter folder path: ")
organize(folder_path)
