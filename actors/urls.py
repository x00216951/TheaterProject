from django.urls import path
from .views import ActorListView, ActorCreateView, ActorDeleteView, ActorUpdateView, ActorDetailView


urlpatterns = [
    path('', ActorListView.as_view(), name='actor_list'),
    path('<uuid:pk>/', ActorDetailView.as_view(), name='actor_detail'),
    path('new/', ActorCreateView.as_view(), name='actor_create'),
    path('<uuid:pk>/update', ActorUpdateView.as_view(), name='actor_update'),
    path('<uuid:pk>/delete', ActorDeleteView.as_view(), name='actor_delete'),
]