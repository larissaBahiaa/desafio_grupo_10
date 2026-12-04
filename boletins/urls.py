from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import BoletimViewSet, resumo

router = DefaultRouter()
router.register("boletins", BoletimViewSet, basename="boletim")
urlpatterns = [
    path("boletins/resumo/", resumo, name="boletim-resumo"),
    *router.urls,
]
