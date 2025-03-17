from django.urls import path
from .views import seating_selection


urlpatterns = [ 
    path('', seating_selection, name='theater'),
]