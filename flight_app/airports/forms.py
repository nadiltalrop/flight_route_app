# DJANGO IMPORTS
from django import forms

# APPLICATION IMPORTS
from .models import AirportRoute, Airport


class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['name', 'code']
from django.core.exceptions import ValidationError
from .models import AirportRoute

class AirportRouteForm(forms.ModelForm):
    class Meta:
        model = AirportRoute
        fields = ['parent', 'child', 'position', 'duration']

    def clean(self):
        cleaned_data = super().clean()
        parent = cleaned_data.get('parent')
        child = cleaned_data.get('child')
        position = cleaned_data.get('position')

        if parent and child:

            # Prevent same airport
            if parent == child:
                raise ValidationError("Parent and child cannot be the same.")

            # Prevent reverse loop
            if AirportRoute.objects.filter(
                parent=child,
                child=parent
            ).exclude(pk=self.instance.pk).exists():
                raise ValidationError("This creates a circular route.")

            # Prevent duplicate left/right
            if AirportRoute.objects.filter(
                parent=parent,
                position=position
            ).exclude(pk=self.instance.pk).exists():
                raise ValidationError(
                    f"{position.capitalize()} position already exists for this airport."
            )

        return cleaned_data
    

class RouteSearchForm(forms.Form):
    airport = forms.ModelChoiceField(queryset=Airport.objects.all())
    direction = forms.ChoiceField(choices=[
        ('left', 'Left'),
        ('right', 'Right')
    ])