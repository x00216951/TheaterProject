from django.shortcuts import render, get_object_or_404 , redirect
from .models import Event
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy


def home(request):
    events = Event.objects.all()
    return render(request, 'base.html', {'events': events})

def event_list(request):
    events = Event.objects.all()
    return render(request, 'shop/event_list.html', {'events': events})


def event_detail(request, pk):  
    event = get_object_or_404(Event, id=pk)  
    return render(request, 'shop/event_detail.html', {'event': event})



class EventCreateView(CreateView):
    model = Event
    fields = ['title', 'description', 'image', 'poster', 'day', 'rating', 'price']
    template_name = "shop/event_new.html"
    success_url = reverse_lazy('home')  


class EventUpdateView(UpdateView):
    model = Event
    template_name = 'shop/event_update.html'
    fields = ['title', 'image', 'poster', 'rating', 'price', 'day']

    def get_success_url(self):
        return reverse_lazy('event_detail', args=[str(self.object.pk)])  


class EventDeleteView(DeleteView):
    model = Event
    template_name = 'shop/event_confirm_delete.html'  
    success_url = reverse_lazy('home')  





