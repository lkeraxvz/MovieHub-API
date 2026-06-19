from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import *

router = DefaultRouter()

router.register('generos', GeneroViewSet)
router.register('peliculas', PeliculaViewSet)
router.register('resenas', ResenaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]