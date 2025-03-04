from django.urls import path
from .views import home, event_list, event_detail  

app_name = 'shop'  ###

urlpatterns = [
<<<<<<< Updated upstream
    path('', home, name='home'),  
    path('events/', event_list, name='event-list'),
    path('events/<uuid:event_id>/', event_detail, name='event-detail'),
=======
    path('', home, name='home'),
    path('events/', event_list, name='event-list'),  # Notice the hyphen
    path('events/<uuid:event_id>/', event_detail, name='event-detail'),  
>>>>>>> Stashed changes
]

