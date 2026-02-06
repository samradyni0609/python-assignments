import sys
import os
import logging
from RenameModule import rename_files

logging.basicConfig(
    filename="assignment.log",
    level=logging.INFO,
    format="%(message)s"
)

def main():
    try:
        
        if len(sys.argv) != 4:
            logging.error("Usage: python DirectoryRename.py <Directory> <OldExt> <NewExt>")
            return

        directory = sys.argv[1]
        old_ext = sys.argv[2]
        new_ext = sys.argv[3]

        if not os.path.isdir(directory):
            logging.error("Directory does not exist")
            return

        if not old_ext.startswith(".") or not new_ext.startswith("."):
            logging.error("Extensions must start with dot (.)")
            return

        rename_files(directory, old_ext, new_ext)

    except Exception as e:
        logging.error(str(e))

if __name__ == "__main__":
    main()
