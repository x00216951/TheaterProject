from django.shortcuts import redirect, render, get_object_or_404
from shop.models import Event  # ✅ Correct import
from .models import Cart, CartItem
from django.core.exceptions import ObjectDoesNotExist

def _cart_id(request):
    """Retrieves or creates a session-based cart ID."""
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart

def add_cart(request, item_id, item_type=None):


    cart, created = Cart.objects.get_or_create(cart_id=_cart_id(request))

    # Get da eventttt (tryna add comments for you guys incase i aint responding :p)
    event = get_object_or_404(Event, id=item_id)

    # Get or create aaaa cart item
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart, 
        event=event,
        defaults={"quantity": 1}
    )

    # Increase da  quantity
    if not created:
        cart_item.quantity += 1

    cart_item.save()
    return redirect('cart:cart_detail')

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
    
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
        'counter': counter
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
