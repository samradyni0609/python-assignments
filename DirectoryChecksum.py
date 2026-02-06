import sys
import os
import logging
from ChecksumModule import display_checksums

logging.basicConfig(filename="assignment.log",level=logging.INFO, format="%(message)s")
    
    
   


def main():
    try:
        
        if len(sys.argv) != 2:
            logging.error("Usage: python DirectoryChecksum.py <DirectoryName>")
            return

        directory = sys.argv[1]

        if not os.path.isdir(directory):
            logging.error("Directory does not exist")
            return

        display_checksums(directory)

    except Exception as e:
        logging.error(str(e))
        
        
        
        
        

if __name__ == "__main__":
    main()
