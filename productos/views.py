from django.shortcuts import redirect, render
from .models import Producto
from .forms import ProductoForm

def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('productos:listar')
    else:
        form = ProductoForm()
    return render(request, 'productos/producto_form.html', {'form': form})

def listar_productos(request):
    productos = Producto.objects.all()
    return render(request, 'productos/producto_list.html', {'productos': productos})


def detalle_producto(request, id):
    producto = Producto.objects.get(id=id)
    return render(request, 'productos/producto_detail.html', {'producto': producto})


def eliminar_producto(request, id):
    producto = Producto.objects.get(id=id)
    if request.method == "POST":
        producto.delete()
        return redirect('productos:listar')
    return render(request, 'productos/producto_confirm_delete.html', {'producto': producto})

def editar_producto(request, id):
    producto = Producto.objects.get(id=id)
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('productos:listar')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'productos/producto_form.html', {'form': form, 'producto': producto})