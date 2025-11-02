from django.shortcuts import render, redirect
from django.core.mail import EmailMessage
from .forms import RegistrationForm, ContactForm

def home(request):
    # home page contains registration form, so render form there too
    form = RegistrationForm()
    return render(request, 'main/home.html', {'form': form})

def about(request):
    return render(request, 'main/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # send email to site admin (console backend will print it)
            cd = form.cleaned_data
            subject = f"Contact Form: {cd['subject']}"
            body = f"From: {cd['name']} <{cd['email']}>\n\n{cd['message']}"
            email = EmailMessage(subject=subject, body=body, to=['admin@example.com'])
            email.send()
            return redirect('thank_you')
    else:
        form = ContactForm()
    return render(request, 'main/contact.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thank_you')
    else:
        form = RegistrationForm()
    return render(request, 'main/register.html', {'form': form})

def thank_you(request):
    return render(request, 'main/thank_you.html')
