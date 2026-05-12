from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TacheViewSet

router = DefaultRouter()
router.register(r'taches', TacheViewSet)

urlpatterns = [
    # Il inclut SEULEMENT les urls générées par le routeur
    path('', include(router.urls)), 
]