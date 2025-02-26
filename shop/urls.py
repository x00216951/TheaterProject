from django.urls import path
from .views import home, event_list, event_detail  

urlpatterns = [
    path('', home, name='home'),  
    path('events/', event_list, name='event-list'),
    path('events/<uuid:event_id>/', event_detail, name='event-detail'),
]

