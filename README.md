# AI Agent Email Sender

This is an AI-powered email sender application built with Python and CrewAI that allows you to send emails programmatically with minimal input.

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables**:
   Create a `.env` file in the project root with the following variables:
   ```
   GMAIL_EMAIL=your_gmail_address@gmail.com
   GMAIL_APP_PASSWORD=your_gmail_app_password
   ```

   Note: For Gmail, you'll need to generate an App Password rather than using your regular password.
   Visit https://myaccount.google.com/apppasswords to generate one.

## Usage

### Interactive Mode
To send an email interactively:
```bash
python src/ai_agent/main.py
```

In this mode, you only need to provide:
1. Recipient email address
2. Information to include in the email

The AI agent will then:
1. Generate a professional subject line
2. Generate a well-structured email body
3. Show you a preview of the email
4. Ask for your confirmation before sending

### Test Mode
To send a test email:
```bash
python src/ai_agent/main.py test
```

## How It Works

The application uses CrewAI to implement a multi-step process:

1. **Subject Generation**: AI generates a professional subject line based on your information
2. **Body Generation**: AI creates a well-structured email body
3. **Preview**: Shows the complete email for your review
4. **Confirmation**: Asks for your approval before sending
5. **Sending**: Sends the email via Gmail's SMTP server

## Security Notes

- Never commit your `.env` file to version control
- Use App Passwords for Gmail rather than your regular password
- Store your credentials securely

## Troubleshooting

If you encounter authentication errors:
1. Verify your Gmail address and App Password are correct
2. Ensure 2-factor authentication is enabled on your Google account
3. Generate a new App Password if the current one isn't working