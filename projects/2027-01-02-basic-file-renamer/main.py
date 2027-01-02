import os

directory = input("Enter the directory path: ")
prefix = input("Enter the prefix for files: ")

files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

for index, filename in enumerate(files):
    extension = os.path.splitext(filename)[1]
    new_name = f"{prefix}_{index + 1}{extension}"
    os.rename(os.path.join(directory, filename), os.path.join(directory, new_name))

print("Files renamed successfully.")
