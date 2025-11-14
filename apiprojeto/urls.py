from django.urls import path, include
from rest_framework.routers import DefaultRouter
# imports relativos (funcionam quando apiprojeto é importado como package)
from .users.views import UserViewSet
from .gastos.views import GastoViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'gastos', GastoViewSet, basename='gasto')

urlpatterns = [
    path('', include(router.urls)),
]