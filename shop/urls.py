from django.urls import path
from .views import home, event_list, event_detail, EventCreateView, EventUpdateView

urlpatterns = [
    path('', home, name='home'),
    path('events/', event_list, name='event_list'),
    path('events/<uuid:pk>/', event_detail, name='event_detail'),  
    path('events/new/', EventCreateView.as_view(), name='event_new'),
    path('events/<uuid:pk>/update/', EventUpdateView.as_view(), name='event_update'),  
]
