import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv
from crewai.tools import tool

# Load .env variables
load_dotenv()
SENDER_EMAIL = os.getenv("GMAIL_EMAIL")
SENDER_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")


@tool
def send_email(to_email: str, subject: str, message: str) -> str:
    """Send an email using Gmail SMTP"""
    # Check if required environment variables are set
    if not SENDER_EMAIL or not SENDER_PASSWORD:
        return "Failed to send email ❌\nError: Missing sender email or password. Please check your .env file."
    
    try:
        msg = EmailMessage()
        msg.set_content(message)
        msg['Subject'] = subject
        msg['From'] = SENDER_EMAIL
        msg['To'] = to_email

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
            smtp.send_message(msg)
        return "Email sent successfully ✅"
    except Exception as e:
        return f"Failed to send email ❌\nError: {e}"