import os

dir_path = "/New Folder"

# Specify the path to the file you want to read
content = os.listdir(dir_path)

for item in content:
    print(item)