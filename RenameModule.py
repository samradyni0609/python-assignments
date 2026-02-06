import os
import logging

def rename_files(directory, old_ext, new_ext):
    
    
    
    try:
        files = os.listdir(directory)
        found = False
        
        
        
        

        for file in files:
            if file.endswith(old_ext):
                old_path = os.path.join(directory, file)
                new_file = file.replace(old_ext, new_ext)
                new_path = os.path.join(directory, new_file)
                
                

                os.rename(old_path, new_path)
                logging.info(f"Renamed: {file} -> {new_file}")
                found = True

        if not found:
            logging.info("No files found with given extension")

    except Exception as e:
        logging.error(str(e))
