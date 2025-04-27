from django.shortcuts import render, get_object_or_404 , redirect
from .models import Event
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin
from .forms import ReviewForm, EventSearchForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse
import random
import smtplib
from email.mime.text import MIMEText
import stripe
from email.mime.multipart import MIMEMultipart



stripe.api_key = "sk_test_51Qxt53JHclSkOU9UFqNwQgGcImZlGZPXmZvPr0VHj5VeGrdV1GZExhaLYCgZkGiQgnQ1iInq2SKEzZc3ULvPjCHx00D7vqV3Vs"


def home(request):
    events = Event.objects.all()  # ✅ defines 'events'
    return render(request, 'base.html', {'events': events})

def event_list(request):
    events = Event.objects.all()
    return render(request, 'shop/event_list.html', {'events': events})


def event_detail(request, pk):
    event = get_object_or_404(Event, id=pk)
    reviews = event.reviews.all()  

    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.event = event
            review.user = request.user 
            review.save()
            return redirect(reverse("shop:event_detail", args=[str(event.pk)]))
    else:
        form = ReviewForm()

    return render(request, "shop/event_detail.html", {
        "event": event,
        "reviews": reviews,
        "form": form
    })

def event_list(request):
    events = Event.objects.all()  
    return render(request, 'shop/event_list.html', {'events': events})

def about_us(request):
    return render(request, 'shop/about_us.html')

class ManagerAccessMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.groups.filter(name='Manager').exists()
    
def event_search_view(request):
    form = EventSearchForm()
    results = None

    if 'query' in request.GET:
        form = EventSearchForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data['query']
            results = Event.objects.filter(title__icontains=query) | Event.objects.filter(description__icontains=query)

    return render(request, 'shop/event_search.html', {'form': form, 'results': results})


class EventCreateView(ManagerAccessMixin, CreateView):
    model = Event
    fields = ['title', 'description', 'image', 'poster', 'day', 'price']
    template_name = "shop/event_new.html"
    success_url = reverse_lazy('home')  


class EventUpdateView(ManagerAccessMixin, UpdateView):
    model = Event
    template_name = 'shop/event_update.html'
    fields = ['title', 'image', 'poster', 'price', 'day']

    def get_success_url(self):
        return reverse_lazy('event_detail', args=[str(self.object.pk)])  


class EventDeleteView(ManagerAccessMixin, DeleteView):
    model = Event
    template_name = 'shop/event_confirm_delete.html'  
    success_url = reverse_lazy('home')



def send_order_confirmation(customer_email, order_number):
    sender_email = "keptizm@gmail.com"
    sender_password = "wjir azgx ydpr ymkl"

    # Create a MIMEMultipart message (supports both plain text and HTML)
    message = MIMEMultipart("alternative")
    message['Subject'] = "🎟️ Your Theater Booking Confirmation"
    message['From'] = sender_email
    message['To'] = customer_email

    # Plain-text version (for very old email clients)
    text = f"""\
Thank you for your order!
Your order number is {order_number}.
We hope you enjoy the show!
"""

    # HTML version
    html = f"""\
<html>
  <body style="font-family: Arial, sans-serif; background-color: #f8f8f8; padding: 20px;">
    <div style="max-width: 600px; margin: auto; background-color: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);">
      <h1 style="color: #5C6BC0;">StagePass 🎭</h1>
      <h2 style="color: #333;">Thank you for your booking!</h2>
      <p style="font-size: 16px; color: #555;">Your order number is: <strong>{order_number}</strong></p>
      <p style="font-size: 16px; color: #555;">We can't wait to see you at the show!</p>
      <a href="http://127.0.0.1:8000/" style="display: inline-block; margin-top: 20px; padding: 10px 20px; background-color: #5C6BC0; color: white; text-decoration: none; border-radius: 5px;">Visit Our Website</a>
    </div>
  </body>
</html>
"""

    # Attach both parts
    part1 = MIMEText(text, "plain")
    part2 = MIMEText(html, "html")

    message.attach(part1)
    message.attach(part2)

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(message)
        print(f"✅ HTML Email successfully sent to {customer_email} with order number {order_number}")
    except Exception as e:
        print(f"❌ Failed to send HTML email to {customer_email}")
        print(f"Error: {e}")



def payment_success(request):
    session_id = request.GET.get('session_id')
    session = stripe.checkout.Session.retrieve(session_id)

    customer_email = session['customer_details']['email']
    order_number = f"ORD-{random.randint(100000, 999999)}"

    send_order_confirmation(customer_email, order_number)

    return render(request, 'shop/payment_success.html', {'order_number': order_number})

def test_email(request):
    test_email_address = "kepmarcus@gmail.com"  # Your email you want to receive the test
    order_number = f"ORD-{random.randint(100000, 999999)}"

    send_order_confirmation(test_email_address, order_number)

    return render(request, 'shop/test_email_success.html', {'order_number': order_number})





