import smtplib
from email.message import EmailMessage

SENDER_EMAIL = "samradyni144@gmail.com"
APP_PASSWORD = "brukzxwsiuzetcli"

def SendMail(receiver_email, subject, body, attachment_path=None):
    try:
        msg = EmailMessage()
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(body)

        if attachment_path:
            with open(attachment_path, "rb") as f:
                file_data = f.read()
                file_name = f.name

            msg.add_attachment(file_data,maintype="application",subtype="octet-stream",filename=file_name)

                               
                               
                               
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER_EMAIL, APP_PASSWORD)
            smtp.send_message(msg)

        return True
    except Exception as e:
        return False
