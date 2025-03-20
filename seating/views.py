from django.shortcuts import render, get_object_or_404
from shop.models import Event

def seating_selection(request, pk):
    event = get_object_or_404(Event, id=pk)  
    return render(request, 'theater1.html', {'event': event})
