import shutil
import os
import datetime

source_folder = "/home/sapebs/source"
backup_folder = "/home/sapebs/backup"

if not os.path.exists(backup_folder):
    os.makedirs(backup_folder)

file_list = os.listdir(source_folder)

for file_name in file_list:
    now = datetime.datetime.now()
    timestamp = now.strftime("%Y%m%d-%H%M%S")
    
    name, extension = os.path.splitext(file_name)
    new_filename = f"{name}-{timestamp}{extension}"
    
    source_file_path = os.path.join(source_folder, file_name)
    backup_path = os.path.join(backup_folder, new_filename)
    
    shutil.copy2(source_file_path, backup_path)
    with open("backup.log", "a") as f:
        f.write(f"{file_name}->{new_filename} at {timestamp}\n")
    
print("Backup Complete")
