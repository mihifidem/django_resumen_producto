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