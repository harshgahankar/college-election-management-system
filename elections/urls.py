from django.urls import path
from . import views

urlpatterns = [
    path('candidates/', views.candidates),
    path('vote/', views.vote),
    path('auth/', views.authenticate_voter),
    path('results/', views.results),
    path('reset/', views.reset_election),


]
