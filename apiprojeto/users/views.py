from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import viewsets
from .serializers import UserSerializer
from rest_framework.permissions import IsAdminUser

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # permita criar usuários via API, mas torne alterações/detalhes restritos a admins
    def get_permissions(self):
        if self.action in ['list', 'destroy', 'partial_update', 'update']:
            return [IsAdminUser()]
        return super().get_permissions()
