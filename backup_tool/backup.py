import os
import shutil
from datetime import datetime

source_folder = "backup_tool/project"
backup_folder = "backup"

os.makedirs(backup_folder, exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
destination = os.path.join(backup_folder, timestamp)

shutil.copytree(source_folder, destination)

print("Backup created at:", destination)