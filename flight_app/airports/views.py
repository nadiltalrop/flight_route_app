from django.shortcuts import render

# Create your views here.

def airport_list(request):
    return render(request, 'airports/airport_list.html')