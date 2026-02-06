import os
import shutil
import logging

def copy_files_by_extension(src_dir, dest_dir, extension):
    try:
        files = os.listdir(src_dir)
        found = False

        for file in files:
            if file.endswith(extension):
                src_path = os.path.join(src_dir, file)
                
                
                
                
                if os.path.isfile(src_path):
                    shutil.copy(src_path, dest_dir)
                    logging.info(f"Copied: {file}")
                    found = True

        if not found:
            logging.info("No files found with given extension")

    except Exception as e:
        logging.error(str(e))
