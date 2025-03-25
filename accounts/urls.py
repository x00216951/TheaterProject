from django.urls import path
from .views import CustomerSignUpView, ManagerSignUpView


urlpatterns = [
    path('signup/', CustomerSignUpView.as_view(), name='cust_signup'),
    path('adminsignup/', ManagerSignUpView.as_view(), name='man_signup'),
]