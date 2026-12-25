import os
import smtplib
import ssl

from pathlib import Path
from dotenv import load_dotenv
from email.message import EmailMessage


# Load environment variables
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)


# Gmail SMTP configuration
SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))


def send_email(to_email: str, subject: str, body: str):

    if not SMTP_EMAIL or not SMTP_PASSWORD:
        raise ValueError("SMTP credentials are missing")

    # Create email message
    message = EmailMessage()

    message["From"] = SMTP_EMAIL
    message["To"] = to_email
    message["Subject"] = subject

    message.set_content(body)

    # Establish secure SMTP connection
    context = ssl.create_default_context()

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=20) as server:

        server.ehlo()

        server.starttls(context=context)

        server.ehlo()

        # Authenticate with Gmail
        server.login(
            SMTP_EMAIL,
            "".join(SMTP_PASSWORD.split())
        )

        # Send email
        server.send_message(message)

    return True