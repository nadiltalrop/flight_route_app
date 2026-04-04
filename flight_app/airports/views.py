from django.shortcuts import render

from airports.models import Airport

# Create your views here.

def airport_list(request):
    airports = Airport.objects.all()

    context = {
        'airports': airports
    }
    return render(request, 'airports/airport_list.html', context=context)