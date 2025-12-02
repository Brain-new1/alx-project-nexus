from celery import shared_task
import time

@shared_task
def send_welcome_email(email: str):
    # simulate delay
    time.sleep(5)
    print(f"Sending welcome email to {email}")
    return "Email sent"
