from django.urls import path, register_converter
from uuid import UUID
from . import views
from .views import full_remove, empty_cart, book_seats



app_name = 'cart'

# Keep the UUIDConverter to handle UUIDs
class UUIDConverter:
    regex = '[0-9a-fA-F-]{36}'

    def to_python(self, value):
        return UUID(value)

    def to_url(self, value):
        return str(value)

register_converter(UUIDConverter, 'uuid')

urlpatterns = [
    # Update this to accept a UUID for item_id
    path('add_to_cart/<item_id>/', views.add_cart, name='add_cart_event'),
    path('', views.cart_detail, name='cart_detail'),
    path('remove/<uuid:item_id>/', views.cart_remove, name='cart_remove'),
    path('remove/<uuid:event_id>/', full_remove, name='full_remove'),
    path('empty_cart/', empty_cart, name='empty_cart'),
    path('book_seats/', book_seats, name='book_seats'),
]
