from django.shortcuts import render, get_object_or_404, redirect
from shop.models import Event
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import SeatBooking, Seat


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