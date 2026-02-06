import sys
import os
import logging
from CopyModule import copy_files

logging.basicConfig(
    filename="assignment.log",
    level= logging.INFO,
    format= "%(message)s"
)

def main():
    try:
       
        if len(sys.argv) != 3:
            logging.error("Usage: python DirectoryCopy.py <SourceDir> <DestinationDir>")
            return
        src_dir = sys.argv[1]
        dest_dir = sys.argv[2]

        if not os.path.isdir(src_dir):
            logging.error("Source directory does not exist")
            return

       
        if not os.path.exists(dest_dir):
            os.mkdir(dest_dir)
            
            logging.info(f"Directory created: {dest_dir}")

        copy_files(src_dir, dest_dir)

    except Exception as e:
        
        
        
        
        logging.error(str(e))

if __name__ == "__main__":
    main()
