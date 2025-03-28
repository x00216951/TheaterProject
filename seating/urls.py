from django.urls import path
from .views import seating_selection, get_booked_seats


urlpatterns = [ 
    path('', seating_selection, name='seating'),
    path('get-seats/', get_booked_seats, name='get-seats'),
]