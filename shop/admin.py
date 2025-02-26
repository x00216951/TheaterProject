from django.contrib import admin
from .models import Event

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
        if isinstance(obj.time, list): 
            return ", ".join(str(time) for time in obj.time) if obj.time else "No showtimes"
        elif isinstance(obj.time, (int, float)):  
            return str(obj.time)
        else:
            return "Invalid time format"



admin.site.register(Event, EventAdmin)