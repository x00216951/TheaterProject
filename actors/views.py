from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import Actor

class ActorListView(ListView):
    model = Actor
    template_name = 'actor_list.html'
    context_object_name = 'actors'

class ActorDetailView(DetailView):
    model = Actor
    template_name = 'actor_detail.html'

class ActorCreateView(CreateView):
    model = Actor
    template_name = 'actor_create.html'
    fields = ['fname', 'lname', 'portrait', 'event', 'description']

class ActorUpdateView(UpdateView):
    model = Actor
    template_name = 'actor_edit.html'
    fields = ['portrait', 'event', 'description']

class ActorDeleteView(DeleteView):
    model = Actor
    template_name = 'actor_delete.html'

