
from django.urls import path
from . import views

urlpatterns = [
    path("", views.listar_despesas, name="listar_despesas"),
    path("nova/", views.cadastrar_despesa, name="cadastrar_despesa"),
    path("editar/<int:pk>/", views.editar_despesa, name="editar_despesa"),
    path("excluir/<int:pk>/", views.excluir_despesa, name="excluir_despesa"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("detalhes/<int:pk>/", views.detalhar_despesa, name="detalhar_despesa"),
    path("categorias/", views.listar_categorias, name="listar_categorias"),
    path("categorias/nova/", views.cadastrar_categoria, name="cadastrar_categoria"),
]
