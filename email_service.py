import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# SMTP Configuration (Mock/Placeholder)
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")

class EmailService:
    def send_support_email(self, to_email: str, student_name: str, risk_level: str, suggestions: list):
        subject = f"Support Resources: MentoAI Wellbeing Check-in"
        
        body = f"""
        Hello {student_name},
        
        This is a supportive check-in from your mentor through MentoAI. 
        We've noticed you might be facing some challenges recently.
        
        Based on our indicators, we've compiled a few steps you might find helpful:
        {chr(10).join(['- ' + s for s in suggestions])}
        
        Your mentor is here to support you. Feel free to reach out directly.
        
        Best,
        MentoAI Support Team
        """
        
        msg = MIMEMultipart()
        msg['From'] = SMTP_USER
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        
        if not SMTP_USER or not SMTP_PASS:
            print("--- MOCK EMAIL START ---")
            print(f"To: {to_email}")
            print(f"Subject: {subject}")
            print(f"Body: {body}")
            print("--- MOCK EMAIL END ---")
            return True

        try:
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(SMTP_USER, SMTP_PASS)
                server.send_message(msg)
            return True
        except Exception as e:
            print(f"SMTP Error: {e}")
            return False

email_service = EmailService()
