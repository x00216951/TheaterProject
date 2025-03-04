from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from bookings.views import add_to_basket, basket_view, remove_from_basket


urlpatterns = [
    path('admin/', admin.site.urls),
<<<<<<< Updated upstream
    path('', include('shop.urls')),  # Include the homepage/shop URLs
    path('basket/', basket_view, name='basket'),
    path('add/<int:product_id>/', add_to_basket, name='add_to_basket'),
    path('remove/<int:product_id>/', remove_from_basket, name='remove_from_basket'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

=======
    path('shop/', include('shop.urls', namespace='shop')),
    path('', include('shop.urls')),
    path('cart/', include('cart.urls')),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
>>>>>>> Stashed changes
