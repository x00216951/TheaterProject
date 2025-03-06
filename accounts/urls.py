from django.urls import path
from .views import CustomerSignUpView, ManagerSignUpView


urlpatterns = [
    path('signup/', CustomerSignUpView.as_view(), name='cust_signup'),
    path('adminSignup/', ManagerSignUpView.as_view(), name='man_signup'),
]