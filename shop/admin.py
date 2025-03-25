from django.contrib import admin
from .models import Event, Product

class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'average_rating', 'price', 'display_days')
    search_fields = ('title',)
    list_filter = ('average_rating', 'price')
    ordering = ('title',)
    fieldsets = (
        ('Event Details', {'fields': ('title', 'image', 'poster', 'average_rating', 'price')}),
        ('Showtimes', {'fields': ('day',)}),
    )

    def display_days(self, obj):
        return obj.day if obj.day else "No schedule"

admin.site.register(Event, EventAdmin)
admin.site.register(Product)
