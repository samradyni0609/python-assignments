import os
import hashlib

def calculate_checksum(file_path):
    hash_obj = hashlib.md5()
    
    
    
    with open(file_path, "rb") as f:
        while True:
            data = f.read(1024)
            if not data:
                break
            hash_obj.update(data)
            
    return hash_obj.hexdigest()

def remove_duplicate_files(directory, logger):
    checksum_dict = {}
    
    

    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)

        if os.path.isfile(file_path):
            checksum = calculate_checksum(file_path)

            if checksum in checksum_dict:
                os.remove(file_path)
                logger.info(file)
            else:
                checksum_dict[checksum] = file_path
