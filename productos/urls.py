#rutas productos
from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('crear/', views.crear_producto, name='crear'),
    path('listar/', views.listar_productos, name='listar'),
    path('detalle/<int:id>/', views.detalle_producto, name='detalle'),
    path('editar/<int:id>/', views.editar_producto, name='editar'),
    path('eliminar/<int:id>/', views.eliminar_producto, name='eliminar'),

    # rutas al controlador por clases
    path('listar2/', views.ProductoListView.as_view(), name='listar2'),
    path('crear2/', views.ProductoCreateView.as_view(), name='crear2'),
    path('detalle2/<int:pk>/', views.ProductoDetailView.as_view(), name='detalle2'),
    path('editar2/<int:pk>/', views.ProductoUpdateView.as_view(), name='editar2'),
    path('eliminar2/<int:pk>/', views.ProductoDeleteView.as_view(), name='eliminar2'),
    

    path('listar_categoria/', views.listar_categorias, name='listar_categoria'),
    path('crear_categoria/', views.crear_categoria, name='crear_categoria'),
    path('eliminar_categoria/<int:id>/', views.eliminar_categoria, name='eliminar_categoria'),
    path('editar_categoria/<int:id>/', views.editar_categoria, name='editar_categoria'),

]