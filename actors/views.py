from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Actor
from django.urls import reverse_lazy
from shop.views import ManagerAccessMixin

class ActorListView(ListView):
    model = Actor
    template_name = 'actor_list.html'
    context_object_name = 'actors'

class ActorDetailView(DetailView):
    model = Actor
    template_name = 'actor_detail.html'

class ActorCreateView(ManagerAccessMixin, CreateView):
    model = Actor
    template_name = 'new_actor.html'
    fields = ['fname', 'lname', 'portrait', 'event', 'description']
    success_url = reverse_lazy('actor_detail')

class ActorUpdateView(ManagerAccessMixin, UpdateView):
    model = Actor
    template_name = 'actor_update.html'
    fields = ['fname', 'lname', 'portrait', 'event', 'description']

class ActorDeleteView(ManagerAccessMixin, DeleteView):
    model = Actor
    template_name = 'actor_delete.html'

