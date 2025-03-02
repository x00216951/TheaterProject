from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseNotFound, HttpResponse
from .models import Event
import uuid

def home(request):
    events = Event.objects.all()
    return render(request, 'base.html', {'events': events})

def event_list(request):
    events = Event.objects.all()
    return render(request, 'shop/event_list.html', {'events': events})


def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'shop/event_detail.html', {'event': event})




