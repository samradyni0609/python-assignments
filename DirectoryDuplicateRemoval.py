import sys
import os
import logging
import DuplicateRemovalModule

logging.basicConfig(filename="Log.txt",level=logging.INFO, format="%(message)s")
    

def main():
    try:
        if len(sys.argv) != 2:
            logging.error("Usage: DirectoryDuplicateRemoval.py <DirectoryName>")
            return
        
        

        directory = sys.argv[1]
        
        

        if not os.path.isdir(directory):
            logging.error("Directory does not exist")
            return
        

        DuplicateRemovalModule.remove_duplicates(directory, logging)

    except Exception as e:
        logging.error(str(e))
        
        

if __name__ == "__main__":
    main()
