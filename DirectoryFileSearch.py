import sys
import os
import logging
from FileSearchModule import display_files

logging.basicConfig(
    filename="assignment.log",
    level=logging.INFO,
    format="%(message)s")


def main():
    try:
        if len(sys.argv) != 3:
            logging.error("Usage: python Assignment31_1.py <DirectoryName> <Extension>")
            return
        
        
        

        directory = sys.argv[1]
        extension = sys.argv[2]

        if not os.path.isdir(directory):
            logging.error("Directory does not exist")
            return
        
        

        display_files(directory, extension)

    except Exception as e:
        logging.error(str(e))

if __name__ == "__main__":
    main()
