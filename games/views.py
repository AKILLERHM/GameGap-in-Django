from rest_framework.response import Response
from rest_framework.decorators import api_view, renderer_classes
from rest_framework.renderers import TemplateHTMLRenderer
from .models import Game


# Create your views here.
@api_view(['GET'])
@renderer_classes([TemplateHTMLRenderer])
def gamespage(request):
    query = Game.objects.all()
    return Response({'games': query}, template_name='games/home.html')