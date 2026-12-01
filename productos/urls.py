#rutas productos
from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('crear/', views.crear_producto, name='crear'),
    path('listar/', views.listar_productos, name='listar'),

]