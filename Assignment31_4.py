import sys
import os
import logging
from CopyExtModule import copy_files_by_extension

logging.basicConfig(
    filename="assignment.log",
    level=logging.INFO,
    format="%(message)s")


def main():
    try:
       
        if len(sys.argv)!= 4:
            logging.error( "Usage: python Assignment31_4.py <SourceDir> <DestDir> <Extension>")
               
            
            return

        src_dir = sys.argv[1]
        dest_dir = sys.argv[2]
        extension = sys.argv[3]

        if not os.path.isdir(src_dir):
            logging.error("Source directory does not exist")
            return

        if not extension.startswith("."):
            logging.error("Extension must start with dot (.)")
            return

        
        if not os.path.exists(dest_dir):
            os.mkdir(dest_dir)
            logging.info(f"Directory created: {dest_dir}")
            
            

        copy_files_by_extension(src_dir, dest_dir, extension)
        
        

    except Exception as e:
        logging.error(str(e))

if __name__ == "__main__":
    main()
