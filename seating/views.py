from django.shortcuts import render, get_object_or_404, redirect
from shop.models import Event
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import SeatBooking, Seat
from cart.models import Cart, CartItem
from cart.views import _cart_id


def seating_selection(request, pk):
    event = get_object_or_404(Event, id=pk)  
    return render(request, 'theater1.html', {'event': event})


def get_booked_seats(request, pk):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        print(pk)
        booked_seats = SeatBooking.objects.filter(event_id=pk).select_related('seat_id')
        data = [
            {
                'row': seat.seat_id.row,
                'number': seat.seat_id.number
            }
            for seat in booked_seats
        ]
        return JsonResponse({'data': data}, safe=False)
    return JsonResponse({'error': 'Invalid request'}, status=400)

def book_seats(request, pk, seats, date):
    event = get_object_or_404(Event, id=pk)

    for seat_code in seats.split(','):  # Expects seats like "A1,B2"
        row = seat_code[0]
        number = seat_code[1:]
        seat = get_object_or_404(Seat, row=row, number=number)

        SeatBooking.objects.create(
            event=event,
            seat_id=seat,
            date=date
        )

    # ✅ Use your model-based cart logic
    cart, created = Cart.objects.get_or_create(cart_id=_cart_id(request))
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        event=event,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart:cart_detail')