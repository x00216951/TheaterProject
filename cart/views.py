from django.shortcuts import redirect, render, get_object_or_404
from shop.models import Event
from .models import Cart, CartItem
from django.core.exceptions import ObjectDoesNotExist
import stripe
from django.conf import settings
from django.urls import reverse
import json

def _cart_id(request):
    """Retrieves or creates a session-based cart ID."""
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart

def add_cart(request, item_id):

    if request.method == "POST":
        seats_in = json.loads(request.body).get("seats_in")
        cart, created = Cart.objects.get_or_create(cart_id=_cart_id(request))
        
        # Get da eventttt (tryna add comments for you guys incase i aint responding :p)
        event = get_object_or_404(Event, id=item_id)

        # Get or create aaaa cart item
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart, 
            event=event,
            #seats=seats_in,
            defaults={"quantity": 1}
        )
        
        # Increase da  quantity
        if not created:
            cart_item.quantity += 1

        cart_item.save()
        #return redirect('cart:cart_detail')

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
                success_url = request.build_absolute_uri(reverse('shop:all_events')),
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


def full_remove(request, item_id):
    """Removes the entire event from the cart regardless of quantity."""
    cart = Cart.objects.get(cart_id=_cart_id(request))
    event = get_object_or_404(Event, id=item_id)
    cart_item = CartItem.objects.get(event=event, cart=cart)
    cart_item.delete()
    return redirect('cart:cart_detail')
