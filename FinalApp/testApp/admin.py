from django.contrib import admin
from .models import FixedTransitStop

@admin.register(FixedTransitStop)
class FixedTransitStopAdmin(admin.ModelAdmin):
    # Controls which columns display in your Django Admin list view
    list_display = ('name', 'transit_type', 'latitude', 'longitude')
    
    # Allows you to filter stops on the right sidebar by their transit type
    list_filter = ('transit_type',)
    
    # Adds a search bar to quickly find stops by name
    search_fields = ('name',)
