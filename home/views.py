from email import message
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .utils import send_email,send_email_with_attachment
from django.conf import settings
# Create your views here.
 
def send_email(request):
    send_email()
    return redirect('/')


 
def send_email(request):
    subject = "Django Email with Attachment test"
    message = "this is a test email with attachment sent from Django application"
    recipient_list = ["bhardwajmukesh2005@gmail.com"]
    file_path = f"{settings.BASE_DIR}/static/images/django.png"
    send_email_with_attachment(subject, message, recipient_list, file_path)
    return redirect('/')





def home(request):
    peoples = [
       {'name':"Rajesh banyal","age":50},
       {'name':"sheetal thakur","age":34},
       {'name':"shruti","age":10}
    ]
    text = "If you want to center that sentence in your HTML (using Bootstrap), you have a few easy choices depending on how you want it centered."
    veg = ['peas','carrot','tomato']
    return render(request,"index.html",context = {'Page' : 'Django tutorial 2025','peoples':peoples, 'text': text,'veg':veg})


def about(request):
    context =  {'page' : 'About'}
    return render(request,'about.html',context)

def contact(request):
    context = {'page' : 'Contact'}
    return render(request,'contact.html',context)


def success_page(request):
    return HttpResponse("<h1> Hey, this is a success page.  </h1>")   