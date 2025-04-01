from django.shortcuts import render, get_object_or_404 , redirect
from .models import Event
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin
from .forms import ReviewForm, EventSearchForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse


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





