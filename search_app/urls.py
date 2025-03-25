from django.urls import path
from .views import EventSearchResultsListView

urlpatterns = [
    path('search/', EventSearchResultsListView.as_view(), name='event_search'),  
]
