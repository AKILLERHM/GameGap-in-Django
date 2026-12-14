from rest_framework import serializers
from .models import Game, GameImage, GameVideo



class GameImageSerializers(serializers.ModelSerializer):

    class Meta:
        model = GameImage
        fields = ['img', 'game']


class GameVideoSerializers(serializers.ModelSerializer):

    class Meta:
        model = GameVideo
        fields = ['vid', 'game']


class GamesSerializers(serializers.ModelSerializer):

    images = GameImageSerializers(many=True, read_only=True)
    videos = GameVideoSerializers(many=True, read_only=True)

    developer = serializers.StringRelatedField(many=True)
    genre = serializers.StringRelatedField(many=True)
    platform = serializers.StringRelatedField(many=True)
    
    class Meta:
        model = Game
        fields = '__all__'