#!/usr/bin/env python
import sys
import warnings
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
import requests
import json

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Load .env for credentials
load_dotenv()
SENDER_EMAIL = os.getenv("GMAIL_EMAIL")
SENDER_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
MODEL_NAME = os.getenv("CREWAI_MODEL")
API_KEY = os.getenv("OPENAI_API_KEY")

def generate_email_with_qwen(topic, information, recipient_email):
    """Generate email subject and body using Qwen model API through OpenRouter"""
    # Prepare the prompt for the Qwen model
    prompt = f"""
Generate a professional email with these details:
Topic: {topic}
Information: {information}
Recipient: {recipient_email}

Create a well-structured, professional email that includes:
1. A subject line
2. A greeting addressed to the recipient
3. Body content based on the information
4. A closing

Format your response exactly like this:
SUBJECT: [Your subject line here]
BODY: 
Dear [Recipient name or title],

[Your email content here]

Best regards,
[Your name or signature]
"""
    
    # API endpoint for OpenRouter
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    # Headers for the API request
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Data for the API request
    data = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000
    }
    
    # Make the API request
    response = requests.post(url, headers=headers, json=data, timeout=30)
    
    if response.status_code != 200:
        raise Exception(f"API request failed with status code {response.status_code}")
    
    # Parse the response
    result = response.json()
    content = result['choices'][0]['message']['content']
    return content

def generate_email_content(topic, information, recipient_email):
    """Generate email subject and body using Qwen model"""
    return generate_email_with_qwen(topic, information, recipient_email)

def send_email(to_email, subject, message):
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

def parse_email_content(content):
    """Parse the generated email content to extract subject and body"""
    lines = content.split('\n')
    subject = ""
    body = ""
    in_body = False
    
    for line in lines:
        if line.startswith("SUBJECT:"):
            subject = line[8:].strip()
        elif line.startswith("BODY:"):
            in_body = True
        elif in_body:
            body += line + "\n"
    
    # Clean up body
    body = body.strip()
    
    return subject.strip(), body.strip()

def run():
    """
    Run the email sender interactively.
    """
    print("=== AI Agent Email Sender ===")
    
    # Check if required environment variables are set
    if not SENDER_EMAIL or not SENDER_PASSWORD:
        print("Error: Missing sender email or password.")
        print("Please set GMAIL_EMAIL and GMAIL_APP_PASSWORD in your .env file.")
        return
    
    # Ask user for minimal inputs
    print("\nEnter email details:")
    recipient_email = input("Recipient email: ")
    topic = input("Email topic/subject: ")
    information = input("Information to include in email: ")

    # Generate email content
    print("\nGenerating email content...")
    content = generate_email_content(topic, information, recipient_email)
    
    # Parse the content
    subject, body = parse_email_content(content)
    
    if not subject or not body:
        print("Error: Could not parse email content properly.")
        return
    
    # Show preview
    print("\n--- EMAIL PREVIEW ---")
    print(f"To: {recipient_email}")
    print(f"Subject: {subject}")
    print(f"\n{body}")
    print("--- END PREVIEW ---")
    
    # Ask for confirmation
    confirmation = input("\nDo you want to send this email? (yes/no): ")
    
    if confirmation.lower() in ['yes', 'y']:
        # Send email
        result = send_email(recipient_email, subject, body)
        print("\nResult:")
        print(result)
    else:
        print("\nEmail not sent.")

def test_run():
    """
    Run the email sender with test inputs.
    """
    print("=== AI Agent Email Sender - Test Mode ===")
    
    # Check if required environment variables are set
    if not SENDER_EMAIL or not SENDER_PASSWORD:
        print("Error: Missing sender email or password.")
        print("Please set GMAIL_EMAIL and GMAIL_APP_PASSWORD in your .env file.")
        return
    
    # Test inputs for congratulations email
    recipient_email = "khushisunilsingh50@gmail.com"
    topic = "Congratulations for your job"
    information = "Congratulations khushi for your job at a big mnc company"

    print(f"Sending test email to: {recipient_email}")
    print(f"Topic: {topic}")
    print(f"Information: {information}")

    # Generate email content
    print("\nGenerating email content...")
    content = generate_email_content(topic, information, recipient_email)
    
    # Parse the content
    subject, body = parse_email_content(content)
    
    if not subject or not body:
        print("Error: Could not parse email content properly.")
        return
    
    # Show preview
    print("\n--- EMAIL PREVIEW ---")
    print(f"To: {recipient_email}")
    print(f"Subject: {subject}")
    print(f"\n{body}")
    print("--- END PREVIEW ---")
    
    # Ask for confirmation
    confirmation = input("\nDo you want to send this email? (yes/no): ")
    
    if confirmation.lower() in ['yes', 'y']:
        # Send email
        result = send_email(recipient_email, subject, body)
        print("\nResult:")
        print(result)
    else:
        print("\nEmail not sent.")

if __name__ == "__main__":
    # Check command line arguments
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_run()
    else:
        run()