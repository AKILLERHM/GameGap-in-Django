from django.contrib import admin
from .models import Game, Developer, Genre, Platform, GameImage, GameVideo



# Register your models here.
admin.site.register(Game)
admin.site.register(Developer)
admin.site.register(Genre)
admin.site.register(Platform)
admin.site.register(GameImage)
admin.site.register(GameVideo)