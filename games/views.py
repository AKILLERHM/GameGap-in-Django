from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, renderer_classes
from rest_framework.renderers import TemplateHTMLRenderer

from .models import Game
from .serializers import GamesSerializers



# Create your views here.
@api_view(['GET'])
@renderer_classes([TemplateHTMLRenderer])
def gamespage(request):
    query = Game.objects.all()
    return Response({'games': query}, template_name='games/home.html')

@api_view(['GET'])
@renderer_classes([TemplateHTMLRenderer])
def gamepage(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    serializer = GamesSerializers(game)
    return Response({'game': serializer.data}, 
                    template_name='games/game_page.html')