import sys
import datetime
from BackupModule import *
from MailModule import *

def main():
    if len(sys.argv) < 2:
        print("Invalid Arguments")
        return

    if sys.argv[1] == "--restore":
        if len(sys.argv) != 4:
            print("Usage: python MarvellousDataShield.py --restore zipfile destination")
            return

        zip_file = sys.argv[2]
        destination = sys.argv[3]

        if RestoreBackup(zip_file, destination):
            print("Restore Completed")
        else:
            print("Restore Failed")

    elif sys.argv[1] == "--history":
        try:
            with open("history.txt", "r") as f:
                print(f.read())
        except:
            print("No history available")

    else:
        source_dir = sys.argv[1]

        if len(sys.argv) >= 3:
            receiver = sys.argv[2]
        else:
            receiver = None

        zip_name, count = BackupDirectory(source_dir)

        if zip_name is None:
            print("Invalid Source Directory")
            return

        log_content = f"""
Backup Started: {datetime.datetime.now()}
Files Copied: {count}
Zip File: {zip_name}
"""

        log_file = CreateLogFile("Logs", log_content)

        UpdateHistory(count, zip_name)

        if receiver:
            SendMail(receiver,"Backup Completed","Backup Successful. Log attached.",log_file)
                     
                     
                     

        print("Backup Completed Successfully")

if __name__ == "__main__":
    main()
