from django.urls import path
from .views import gamespage, gamepage

urlpatterns = [

    path('', gamespage, name="Home"),
    path('game/<int:game_id>/', gamepage, name="GameDetails"),

]