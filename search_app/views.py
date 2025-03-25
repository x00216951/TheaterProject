from django.views.generic import ListView
from django.db.models import Q
from shop.models import Event  # Ensure Event is imported from the correct app

class EventSearchResultsListView(ListView):
    model = Event
    context_object_name = 'event_list'
    template_name = 'search.html'  # Corrected path

    def get_queryset(self):
        query = self.request.GET.get('q')
        return Event.objects.filter(Q(title__icontains=query) | Q(description__icontains=query))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q')
        return context
