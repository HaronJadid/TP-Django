from rest_framework import viewsets
from .models import Tache
from .serializers import TacheSerializer
from django.shortcuts import render

class TacheViewSet(viewsets.ModelViewSet):
    queryset = Tache.objects.all()
    serializer_class = TacheSerializer

def index_front(request):
    return render(request, 'index.html')