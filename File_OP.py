import os
import shutil

path = os.getcwd()


file_types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.odt'],
    'Videos': ['.mp4', '.avi', '.mov', '.mkv', '.flv'],
    'Music': ['.mp3', '.wav', '.aac', '.flac'],
    'Archives': ['.zip', '.rar', '.tar', '.gz', '.7z']
    }

print(f"Este é o :\n{path}")

def sort():
    for item in file_types:
        folder_path = os.path.join(path, "Sorted", item)
        os.makedirs(folder_path, exist_ok=True)

        for file in os.listdir(path):
            full_file_path = os.path.join(path, file)
            if os.path.isfile(full_file_path):
                continue
            file_extension = os.path.splitext(file)[-1].lower()
            if file_extension in file_types[item]:
                shutil.move(full_file_path, os.path.join(folder_path, file))

sort()