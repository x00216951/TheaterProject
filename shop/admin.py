from django.contrib import admin
from .models import Event, Product

class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'rating', 'display_showtimes')
    search_fields = ('title',)
    list_filter = ('rating',)
    ordering = ('title',)
    fieldsets = (
        ('Event Details', {'fields': ('title', 'image', 'poster', 'rating')}),
        ('Showtimes', {'fields': ('time',)}),
    )

    def display_showtimes(self, obj):
        if obj.time:
            return ", ".join(str(time) for time in obj.time)
        return "No showtimes"

<<<<<<< Updated upstream

admin.site.register(Event, EventAdmin)
=======
admin.site.register(Event, EventAdmin)
admin.site.register(Product)
>>>>>>> Stashed changes
