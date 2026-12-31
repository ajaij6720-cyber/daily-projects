import os
import shutil

folder_path = input("Enter the folder path to organize: ")
files = os.listdir(folder_path)

for file in files:
    name, extension = os.path.splitext(file)
    if not extension:
        continue
    
    ext_folder = os.path.join(folder_path, extension[1:].upper())
    
    if not os.path.exists(ext_folder):
        os.makedirs(ext_folder)
        
    shutil.move(os.path.join(folder_path, file), os.path.join(ext_folder, file))

print("Files organized successfully.")
