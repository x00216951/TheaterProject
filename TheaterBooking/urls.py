from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from bookings.views import add_to_basket, basket_view, remove_from_basket
from seating.views import book_seats


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(('shop.urls', 'shop'), namespace='shop')),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/", include('accounts.urls')),
    path('basket/', basket_view, name='basket'),
    path('add/<int:product_id>/', add_to_basket, name='add_to_basket'),
    path('remove/<int:product_id>/', remove_from_basket, name='remove_from_basket'),
    path('cart/', include('cart.urls')),
    path('book-seats/', book_seats, name='book_seats'),
    path('contact/', include('contact.urls')),

    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
