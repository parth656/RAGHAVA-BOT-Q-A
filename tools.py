import os
import smtplib
from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

load_dotenv()


def pdfcreator(content):
    filename = os.getenv("PDF_FILE", "output.pdf")

    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    y = height - 50

    for line in content.split("\n"):
        c.drawString(50, y, line)
        y -= 20

        if y < 50:
            c.showPage()
            y = height - 50

    c.save()
    return filename


def textfilecreator(content):
    filename = os.getenv("TEXT_FILE", "output.txt")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return filename


def send_email(content, receiver_email=None):
    sender_email = os.getenv("SENDER_EMAIL")
    app_password = os.getenv("APP_PASSWORD")
    env_receiver_email = os.getenv("RECEIVER_EMAIL")
    subject = os.getenv("EMAIL_SUBJECT", "Generated Content")

    final_receiver = receiver_email or env_receiver_email

    if not sender_email:
        raise ValueError("SENDER_EMAIL is missing in .env file")

    if not app_password:
        raise ValueError("APP_PASSWORD is missing in .env file")

    if not final_receiver:
        raise ValueError("Receiver email is required")

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = final_receiver
    msg["Subject"] = subject

    msg.attach(MIMEText(content, "plain", "utf-8"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)

    return True