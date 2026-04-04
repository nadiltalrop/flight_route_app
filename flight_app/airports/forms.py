# DJANGO IMPORTS
from django import forms

# APPLICATION IMPORTS
from .models import AirportRoute, Airport


class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['name', 'code']

class AirportRouteForm(forms.ModelForm):
    class Meta:
        model = AirportRoute
        fields = ['parent', 'child', 'position', 'duration']