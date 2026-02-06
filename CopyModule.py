import os
import shutil
import logging

def copy_files(src_dir, dest_dir):
    
    
    
    try:
        files = os.listdir(src_dir)

        if not files:
            logging.info("Source directory is empty")
            return
        
        

        for file in files:
            src_path = os.path.join(src_dir, file)

            if os.path.isfile(src_path):
                shutil.copy(src_path, dest_dir)
                logging.info(f"Copied: {file}")
                
                

    except Exception as e:
        logging.error(str(e))
