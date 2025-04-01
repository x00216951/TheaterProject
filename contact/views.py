from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .forms import ContactForm
from django.contrib import messages

def contact_us(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            send_contact_email(request, form.cleaned_data)
            messages.success(request, "Thanks for reaching out! We'll be in touch soon.")
            return redirect('contact:contact_us')
    else:
        form = ContactForm()
    return render(request, 'contact_us.html', {'form': form})



def send_contact_email(request, form_data):
    try:
        send_mail(
            subject=f"Message from {form_data['name']}",
            message=form_data['message'],
            from_email='no-reply@stagepass.com',
            recipient_list=['support@stagepass.com'],  # Replace with your dev/test email
            fail_silently=False,
            html_message=f"""
                <p><strong>From:</strong> {form_data['name']} ({form_data['email']})</p>
                <p><strong>Message:</strong></p>
                <p>{form_data['message']}</p>
            """
        )
    except Exception as e:
        print(f"Email failed: {e}")