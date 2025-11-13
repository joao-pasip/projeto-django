"""
URL configuration for funcionario project.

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
from . import views

urlpatterns = [
    path("website/", include("website.urls")),
    path("admin/", admin.site.urls),
    path("", views.listar_funcionarios, name="listar_funcionarios"),
    path("cadastrar/", views.cadastrar_funcionarios, name="cadastrar_funcionarios"),
    path(
        "detalhes/<int:id>/", views.detalhes_funcionarios, name="detalhes_funcionarios"
    ),
    path("editar/<int:id>/", views.editar_funcionarios, name="editar_funcionarios"),
    path("excluir<int:id>/", views.excluir_funcionarios, name="excluir_funcionarios"),
]
