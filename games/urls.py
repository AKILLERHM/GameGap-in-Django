from django.urls import path
from .views import gamespage

urlpatterns = [

    path('', gamespage, name="Home"),

]