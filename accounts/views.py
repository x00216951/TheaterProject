from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth.models import Group
from .forms import CustomUserCreationForm
from .models import CustomUser
from django.contrib.auth.mixins import UserPassesTestMixin


# Create your views here.
class CustomerSignUpView(CreateView):
    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        customer_group, created = Group.objects.get_or_create(name='Customer')
        self.object.groups.add(customer_group)
    
        return response

class ManagerSignUpView(UserPassesTestMixin, CreateView):
    model = CustomUser
    form_class = CustomUserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        customer_group, created = Group.objects.get_or_create(name='Manager')
        self.object.groups.add(customer_group)
        
        return response

    def test_func(self):
        return self.request.user.is_staff