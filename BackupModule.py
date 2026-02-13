import os
import zipfile
import datetime
import shutil

def CreateFolderIfNotExists(folder_name):
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)

def CreateLogFile(log_folder, content):
    CreateFolderIfNotExists(log_folder)

    filename = os.path.join(log_folder,"Log_%s.log" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
                

    with open(filename, "w") as f:
        f.write(content)

    return filename

def BackupDirectory(source_dir, exclude_ext=None):
    if exclude_ext is None:
        exclude_ext = [".tmp", ".log", ".exe"]

    if not os.path.exists(source_dir):
        return None, 0

    CreateFolderIfNotExists("Backup")

    zip_name = "Backup/Backup_%s.zip" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    count = 0

    with zipfile.ZipFile(zip_name, 'w') as zipf:
        for foldername, subfolders, filenames in os.walk(source_dir):
            for file in filenames:
                if not any(file.endswith(ext) for ext in exclude_ext):
                    filepath = os.path.join(foldername, file)
                    zipf.write(filepath)
                    count += 1

    return zip_name, count

def RestoreBackup(zip_file, destination):
    if not os.path.exists(zip_file):
        return False

    with zipfile.ZipFile(zip_file, 'r') as zipf:
        zipf.extractall(destination)

    return True

def UpdateHistory(count, zip_name):
    size = os.path.getsize(zip_name)

    with open("history.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} | Files: {count} | Size: {size} bytes\n")
