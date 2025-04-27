from django.shortcuts import render, get_object_or_404, redirect
from shop.models import Event
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import SeatBooking, Seat


def seating_selection(request, pk):
    event = get_object_or_404(Event, id=pk)
   
    time = request.GET.get('time')
    day = request.GET.get('day')
    timeday = request.GET.get('timeday')

    if timeday:
        timeday = timeday.split(' ')
        return render(request, 'theater1.html', {'event': event, 'time': timeday[1], 'day': timeday[0]})
    else:
        return render(request, 'theater1.html', {'event': event, 'time': time, 'day': day})


def get_booked_seats(request, pk):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        selected_time = request.GET.get('time')
        booked_seats = SeatBooking.objects.filter(event_id=pk, time=selected_time).select_related('seat_id')
        data = [
            {
                'row': seat.seat_id.row,
                'number': seat.seat_id.number
            }
            for seat in booked_seats
        ]
        return JsonResponse({'data': data}, safe=False)
    return JsonResponse({'error': 'Invalid request'}, status=400)