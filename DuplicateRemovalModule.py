import os
import hashlib

def get_checksum(file_path):
    hobj = hashlib.md5()
    
    
    with open(file_path,"rb") as f:
        while True:
            data = f.read(1024)
            if not data:
                break
            hobj.update(data)
            
            
    return hobj.hexdigest()

def remove_duplicates(directory,logger):
    checksum_dict = {}
    
    

    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)

        if os.path.isfile(file_path):
            checksum = get_checksum(file_path)
            

            if checksum in checksum_dict:
                os.remove(file_path)
                logger.info(file)
            else:
                checksum_dict[checksum] = file_path
