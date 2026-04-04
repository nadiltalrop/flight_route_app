# DJANGO IMPORTS
from django.shortcuts import render, redirect

# APPLICATION IMPORTS
from airports.models import Airport, AirportRoute
from .forms import AirportForm, AirportRouteForm


# Create your views here.
def airport_list(request):
    airports = Airport.objects.all()

    context = {
        'airports': airports
    }
    return render(request, 'airports/airport_list.html', context=context)


def add_airport(request):
    form = AirportForm(request.POST or None)

    if form.is_valid():
        form.save()
         # after save, redirect to airport list page
        return redirect('airport_list') 

    return render(request, 'airports/add_airport.html', {'form': form})


def airport_route(request):
    routes = AirportRoute.objects.all()

    context = {
        'routes': routes
    }
    return render(request, 'routes/airport_route.html', context=context)