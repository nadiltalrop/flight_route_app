# DJANGO IMPORTS
from django.contrib import admin

# APPLICATION IMPORTS
from .models import Airport, AirportRoute


# Register your models here.
class AirportAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'code')

admin.site.register(Airport, AirportAdmin)

class AirportRouteAdmin(admin.ModelAdmin):
    list_display = ('id', 'parent', 'child', 'position', 'duration')
admin.site.register(AirportRoute, AirportRouteAdmin)