from rest_framework import serializers
from .models import Game, GameImage, GameVideo


class GamesSerializers(serializers.ModelSerializer):

    class Meta:
        model = Game
        fields = '__all__'


class GameImageSerializers(serializers.ModelSerializer):

    class Meta:
        model = GameImage
        fields = ['img']


class GameVideoSerializers(serializers.ModelSerializer):

    class Meta:
        model = GameVideo
        fields = ['vid']