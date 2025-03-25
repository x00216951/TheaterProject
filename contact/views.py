from django.core.mail import send_mail
from django.shortcuts import render
from .forms import ContactForm

def contact_view(request):
    form = ContactForm(request.POST or None)
    if form.is_valid():
        send_mail(
            subject=f"Contact from {form.cleaned_data['name']}",
            message=form.cleaned_data['message'],
            from_email=form.cleaned_data['email'],
            recipient_list=['your-email@example.com'],  # <-- your email
        )
        return render(request, "contact/thank_you.html")

    return render(request, "contact/contact.html", {"form": form})
