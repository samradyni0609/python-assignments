import os
import sys
import time
import psutil
import smtplib
import ssl
from email.message import EmailMessage

SENDER_EMAIL = "samradyni144@gmail.com"
SENDER_PASSWORD = "brukzxwsiuzetcli"

def CreateLogDirectory(folder):
    if not os.path.exists(folder):
        os.mkdir(folder)
    return folder

def ProcessScan():
    process_list = []

    for proc in psutil.process_iter(['pid', 'name']):
        try:
            process_list.append({ "pid": proc.info['pid'], "name": proc.info['name'],"cpu": proc.cpu_percent(interval=0.1),"memory": proc.memory_percent()})
               
               
        except:
            continue

    return process_list

def CreateLog(folder):

    folder = CreateLogDirectory(folder)

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(folder, f"PSS_{timestamp}.log")

    processes = ProcessScan()

    with open(filename, "w") as f:

        f.write("Platform Surveillance Report\n")
        f.write("Generated At : " + time.ctime() + "\n")
        f.write("-" * 50 + "\n\n")

        f.write(f"Total Processes : {len(processes)}\n\n")

        for p in processes:
            f.write(f"Name : {p['name']}\n")
            f.write(f"PID : {p['pid']}\n")
            f.write(f"CPU % : {p['cpu']}\n")
            f.write(f"Memory % : {p['memory']}\n")
            f.write("-" * 40 + "\n")

    return filename



def SendEmail(logfile, receiver):

    try:
        msg = EmailMessage()
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver
        msg["Subject"] = "Platform Surveillance Report"

        msg.set_content("Please find attached the system log report.")

    
        with open(logfile, "rb") as f:
            file_data = f.read()
            file_name = os.path.basename(logfile)

        msg.add_attachment(file_data, maintype="application",subtype="octet-stream", filename=file_name)
                          
                           
                          

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)

        print(" Email Sent Successfully")

    except Exception as e:
        print(" Email Sending Failed")
        print("Error:", e)


def main():

    if len(sys.argv) != 3:
        print("Usage: python PlatformSurveillance.py <LogFolder> <ReceiverEmail>")
        return

    folder = sys.argv[1]
    receiver = sys.argv[2]

    logfile = CreateLog(folder)

    SendEmail(logfile, receiver)


if __name__ == "__main__":
    main()
