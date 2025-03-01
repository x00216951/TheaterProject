from django.contrib import admin
from .models import Event

class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'rating', 'display_days')
    search_fields = ('title',)
    list_filter = ('rating',)
    ordering = ('title',)
    fieldsets = (
        ('Event Details', {'fields': ('title', 'image', 'poster', 'rating')}),
        ('Showtimes', {'fields': ('day',)}),
    )

    def display_days(self, obj):
        return obj.day if obj.day else "No schedule"

admin.site.register(Event, EventAdmin)
