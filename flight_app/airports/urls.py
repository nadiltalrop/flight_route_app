# DJANGO IMPORTS
from django.contrib import admin
from django.urls import path

# APPLICATION IMPORTS
from . import views


urlpatterns = [
    # Airport URLs
    path('', views.airport_list, name='airport_list'),
    path('add-airport/', views.add_airport, name='add_airport'),

    # Airport Route URLs
    path('routes/', views.airport_route, name='airport_route'),
    path('add-route/', views.add_airport_route, name='add_airport_route'),

    # Search
    path('search/', views.search_route, name='search_route'),
    path('longest-duration/', views.longest_duration, name='longest_duration'),
    path('shortest-duration/', views.shortest_duration, name='shortest_duration'),
]
