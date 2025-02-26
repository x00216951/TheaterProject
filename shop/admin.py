from django.contrib import admin
from .models import Event

# admin.register(Event)
# class EventAdmin(admin.ModelAdmin):
#     list_display = ('title', 'rating', 'display_showtimes')
#     search_fields = ('title',)
#     list_filter = ('rating',)
#     ordering = ('title',)
#     fieldsets = (
#         ('Event Details', {'fields': ('title', 'image', 'poster', 'rating')}),
#         ('Showtimes', {'fields': ('time',)}),
#     )

#     def display_showtimes(self, obj):
#         return ", ".join(obj.time) if obj.time else "No showtimes"
#     display_showtimes.short_description = "Showtimes"
