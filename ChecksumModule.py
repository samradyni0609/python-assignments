import os
import hashlib
import logging

def calculate_checksum(file_path):
    hash_obj =hashlib.md5()
    

    with open(file_path,"rb") as f:
        while True:
            data = f.read(1024)
            if not data:
                break
            hash_obj.update(data)
            
            

    return hash_obj.hexdigest()


def display_checksums(directory):
    try:
        files = os.listdir(directory)
        found = False
        
        
        

        for file in files:
            file_path = os.path.join(directory, file)
            
            

            if os.path.isfile(file_path):
                checksum = calculate_checksum(file_path)
                logging.info(f"{file} : {checksum}")
                found = True
                
                

        if not found:
            logging.info("No files found in directory")

    except Exception as e:
        logging.error(str(e))
