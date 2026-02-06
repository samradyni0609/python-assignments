import os
import logging

def display_files(directory, extension):
    try:
        files = os.listdir(directory)
        found = False
        
        
        
        
        

        for file in files:
            if file.endswith(extension):
                logging.info(file)
                found = True

        if not found:
            logging.info("No files found with given extension")

    except Exception as e:
        logging.error(str(e))
