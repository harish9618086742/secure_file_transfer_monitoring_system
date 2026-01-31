import smtplib
from email.message import EmailMessage
from src.config import EMAIL_CONFIG

def send_email_alert(subject, body):
    msg = EmailMessage()
    msg["From"] = EMAIL_CONFIG["from_email"]
    msg["To"] = EMAIL_CONFIG["to_email"]
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP(EMAIL_CONFIG["smtp_server"], EMAIL_CONFIG["smtp_port"]) as server:
            server.starttls()
            server.login(
                EMAIL_CONFIG["from_email"],
                EMAIL_CONFIG["app_password"]
            )
            server.send_message(msg)
    except Exception as e:
        print(f"[EMAIL ERROR] {e}")
