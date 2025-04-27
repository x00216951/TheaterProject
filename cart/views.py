from django.shortcuts import redirect, render, get_object_or_404
from shop.models import Event
from .models import Cart, CartItem
from django.core.exceptions import ObjectDoesNotExist
import stripe
from django.conf import settings
from django.urls import reverse
import json
from django.http import JsonResponse
from stripe import StripeError
from seating.models import Seat, SeatBooking
import datetime

def _cart_id(request):
    """Retrieves or creates a session-based cart ID."""
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart

def add_cart(request, item_id):

    if request.method == "POST":
        seats_in = json.loads(request.body).get("seats_in", {})
        time_in = json.loads(request.body).get("time_in")
        seats = seats_in.get("seats", [])
        cart, created = Cart.objects.get_or_create(cart_id=_cart_id(request))
        
        # Get da eventttt (tryna add comments for you guys incase i aint responding :p)
        event = get_object_or_404(Event, id=item_id)
        
        if CartItem.objects.filter(cart=cart, event=event).exists():
            cart_item = CartItem.objects.get(cart=cart, event=event)
            cart_item.seats = seats
            cart_item.quantity = len(seats)
            cart_item.time = time_in
        else:
            cart_item = CartItem.objects.create(
                cart=cart, 
                event=event,
                seats=seats,
                quantity = len(seats),
                time = time_in
            )

        cart_item.save()
        return JsonResponse({
            "message": "Seats added to cart",
            "redirect_url": "/cart/"
        })
    return JsonResponse({"error": "Invalid request"}, status=400)

def cart_detail(request, total=0, counter=0, cart_items=None):
    """Displays the cart details for events."""
    
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, active=True)
        
        for cart_item in cart_items:
            total += cart_item.event.price * cart_item.quantity
            counter += cart_item.quantity
    except ObjectDoesNotExist:
        pass
    
    stripe.api_key = settings.STRIPE_SECRET_KEY
    stripe_total = int(total * 100)  # Convert total to cents
    description = 'Online Shop - New Order'
    

    if request.method == 'POST':
        try:
            # Create a new Stripe Checkout session
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': 'eur',
                        'product_data': {
                            'name': 'Your Theater Booking',
                        },
                        'unit_amount': int(stripe_total)  
                    },
                    'quantity': 1,
                }],
                mode='payment',
 		        billing_address_collection='required', 
                shipping_address_collection={},
                payment_intent_data={'description': description},
                success_url=request.build_absolute_uri(reverse('cart:book_seats'))+ f"?session_id={{CHECKOUT_SESSION_ID}}",
                cancel_url=request.build_absolute_uri(reverse('cart:cart_detail')),    
            )
            # Redirect to Stripe Checkout
            return redirect(checkout_session.url, code=303)
        except Exception as e:
            # Render the template with an error message
            return render(request, 'cart.html', {
                'cart_items': cart_items,
                'total': total,
                'counter': counter,
                'error': str(e),  # Display error if there's an issue with Stripe
            })
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
        'counter': counter,
    })


def cart_remove(request, item_id):
    cart = Cart.objects.get(cart_id=_cart_id(request))
    event = get_object_or_404(Event, id=item_id)  
    cart_item = CartItem.objects.get(event=event, cart=cart)  
    
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    
    return redirect('cart:cart_detail')


def full_remove(request, event_id):
    """Removes the entire event from the cart regardless of quantity."""
    cart = Cart.objects.get(cart_id=_cart_id(request))
    event = get_object_or_404(Event, id=event_id)
    cart_item = CartItem.objects.filter(event=event, cart=cart)
    cart_item.delete()
    print("yo")
    return redirect('cart:cart_detail')

def empty_cart(request):
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, active=True)
        cart_items.delete()
        cart.delete()
        return redirect('shop:all_events')
    except Cart.DoesNotExist:
        pass
        return redirect('cart:cart_detail')

def book_seats(request):
    
    session_id = request.GET.get('session_id')
    if not session_id:
        raise ValueError("Session ID not found.")
    try:
        session = stripe.checkout.Session.retrieve(session_id)
    except StripeError as e:
        return redirect("shop:all_products")
    customer_details = session.customer_details
    if not customer_details or not customer_details.address:
        raise ValueError("Missing information in the Stripe session.")
    customer_name = customer_details.name
    print(customer_name)
    customer_email_address = customer_details.email

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, active=True)
    except ObjectDoesNotExist:
        return redirect("shop:all_events")
    except Exception as e:
        print(f"Error: {e}")
        return redirect("shop:all_events")
    for item in cart_items:
        event = item.event
        seats = item.seats
        date = item.time
        email = customer_email_address
        name = customer_name
        for seat in seats:
            try:

                row = seat.get('row')
                number = seat.get('number')
                seat = get_object_or_404(Seat, row=row, number=number)

                SeatBooking.objects.create(
                    event_id=event,
                    seat_id=seat,
                    time=date,
                    cust_name=name,
                    cust_email=email
                )
            except Exception as e:
                print(f"Error: {e}")
                return redirect("shop:all_events")
        
    return redirect('cart:empty_cart')