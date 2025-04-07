from django.urls import path
from .views import ActorListView, ActorCreateView, ActorDeleteView, ActorUpdateView, ActorDetailView


urlpatterns = [
    path('', ActorListView.as_view(), name='actor_list'),
]