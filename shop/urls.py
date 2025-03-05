from django.urls import path
from .views import home, event_list, event_detail, EventCreateView

urlpatterns = [
    path('', home, name='home'),
    path('events/', event_list, name='event-list'),
    path('events/<uuid:event_id>/', event_detail, name='event-detail'),  
    path('events/new', EventCreateView.as_view(), name="event_new"),
]
