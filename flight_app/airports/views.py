# DJANGO IMPORTS
from django.shortcuts import render, redirect

# APPLICATION IMPORTS
from airports.models import Airport, AirportRoute
from .forms import AirportForm, AirportRouteForm, RouteSearchForm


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

def add_airport_route(request):
    form = AirportRouteForm(request.POST or None)

    if form.is_valid():
        form.save()
         # after save, redirect to route list page
        return redirect('airport_route') 

    return render(request, 'routes/add_airport_route.html', {'form': form})


def search_route(request):
    form = RouteSearchForm(request.POST or None)
    result = None

    if form.is_valid():
        current = form.cleaned_data['airport']
        direction = form.cleaned_data['direction']

        # Keep track of visited airports to prevent infinite loops
        visited = set()

        # Traverse until no further node exists in the selected direction
        while current.id not in visited:
            visited.add(current.id)

            route = AirportRoute.objects.select_related('child').filter(
                parent=current,
                position=direction
            ).first()

            if not route:
                break

            current = route.child

        result = current

    return render(request, 'search/search_route.html', {
        'form': form,
        'result': result
    })

def longest_duration(request):
    longest_route = AirportRoute.objects.order_by('-duration').first()

    context = {
        'route': longest_route
    }
    return render(request, 'search/longest.html', context=context)

def shortest_duration(request):
    shortest_route = AirportRoute.objects.order_by('duration').first()

    context = {
        'route': shortest_route
    }
    return render(request, 'search/shortest.html', context=context)