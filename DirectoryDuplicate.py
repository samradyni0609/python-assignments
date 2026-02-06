import sys
import os
import logging
from DuplicateModule import find_duplicate_files

logging.basicConfig(filename="Log.txt", level=logging.INFO, format="%(message)s")
    
   
def main():
    
    
    try:
        
        if len(sys.argv) != 2:
            logging.error("Usage: python DirectoryDuplicate.py <DirectoryName>")
            return

        directory = sys.argv[1]

        if not os.path.isdir(directory):
            logging.error("Directory does not exist")
            return

        find_duplicate_files(directory)

    except Exception as e:
        logging.error(str(e))
        
        
        

if __name__ == "__main__":
    main()
