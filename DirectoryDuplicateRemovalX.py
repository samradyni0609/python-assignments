import sys
import os
import logging
import time
import DuplicateRemovalModuleX

logging.basicConfig(filename="Log.txt",level=logging.INFO, format="%(message)s")
    

def main():
    try:
        start_time = time.time()

        if len(sys.argv) != 2:
            logging.error("Usage: DirectoryDuplicateRemoval.py <DirectoryName>")
            return

        directory = sys.argv[1]

        if not os.path.isdir(directory):
            logging.error("Directory does not exist")
            return

        DuplicateRemovalModuleX.remove_duplicate_files(directory, logging)

        end_time = time.time()
        execution_time = end_time - start_time

        logging.info(f"Execution Time: {execution_time} seconds")

    except Exception as e:
        logging.error(str(e))
        
        
        
        
        
        
        
        
        

if __name__ == "__main__":
    main()
