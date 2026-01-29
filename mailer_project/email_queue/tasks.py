from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import EmailQueue
from datetime import datetime

@shared_task
def send_email_task(email_queue_id):
    """
    Background task to send email from queue
    """
    try:
        email_obj = EmailQueue.objects.get(id=email_queue_id)
        
        # Send the email
        send_mail(
            subject=email_obj.subject,
            message=email_obj.body,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email_obj.recipient.email],
            fail_silently=False,
        )
        
        # Update status to sent
        email_obj.status = 'sent'
        email_obj.sent_at = datetime.now()
        email_obj.save()
        
        return f"Email sent to {email_obj.recipient.email}"
    
    except Exception as e:
        email_obj = EmailQueue.objects.get(id=email_queue_id)
        email_obj.status = 'failed'
        email_obj.error_message = str(e)
        email_obj.save()
        return f"Error sending email: {str(e)}"
