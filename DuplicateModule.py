import os
import hashlib
import logging

def get_checksum(file_path):
    hash_obj = hashlib.md5()
    
    
    with open(file_path,"rb") as f:
        for chunk in iter(lambda: f.read(1024), b""):
            hash_obj.update(chunk)
            
            
    return hash_obj.hexdigest()


def find_duplicate_files(directory):
    try:
        checksum_dict = {}
        duplicates_found = False
        
        

        for file in os.listdir(directory):
            file_path = os.path.join(directory, file)

            if os.path.isfile(file_path):
                checksum = get_checksum(file_path)

                if checksum in checksum_dict:
                    logging.info(file)
                    duplicates_found = True
                else:
                    checksum_dict[checksum] = file
                    
                    

        if not duplicates_found:
            logging.info("No duplicate files found")
            
            

    except Exception as e:
        logging.error(str(e))
