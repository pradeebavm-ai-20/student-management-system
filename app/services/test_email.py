from app.services.email_service import send_email


send_email(
    to_email="securesyspro20@gmail.com",
    subject="SMTP Test - Student Management System",
    body="""
    Hello!

    This is a test email from my FastAPI Student Management System.

    Gmail SMTP integration is working successfully!

    Regards,
    Student Management System
    """
)

print("Email sent successfully!")