from .models import Student
import time
import os
from django.core.mail import send_mail,EmailMessage
from django.conf import settings # used to access email settings from settings.py 

def run_this_function():
    print("Function Started")
    time.sleep(2)
    print("Function executed") 


def send_email():
    subject = "Django Email test"
    message = "this is a test email sent from Django application"
    from_email = settings.EMAIL_HOST_USER # accessing email from settings.py
    recipient_list = ["bhardwajmukesh2005@gmail.com"]
    send_mail(subject, message, from_email, recipient_list) # using send_mail function to send email



def send_email_with_attachment(subject, message, recipient_list, file_path):
    mail = EmailMessage(subject=subject,body=message,from_email=settings.EMAIL_HOST_USER,
                        to=recipient_list)
    
    if os.path.exists(file_path):
        mail.attach_file(file_path)
    else:
        print("File not found:", file_path)



    mail.attach_file(file_path)
    mail.send()