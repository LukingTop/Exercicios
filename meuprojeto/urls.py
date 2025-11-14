"""
URL configuration for meuprojeto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('meusite.urls')),

    # expõe a API em /api/
    path('api/', include('apiprojeto.urls')),

    # login para a Browsable API (opcional, útil para testar POST/PUT/DELETE)
    path('api-auth/', include('rest_framework.urls')),
]

handler404 = 'meusite.views.custom_404_view'
handler403 = 'meusite.views.custom_403_view'
handler500 = 'meusite.views.custom_500_view'
