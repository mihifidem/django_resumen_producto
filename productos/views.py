from django.shortcuts import redirect, render
from .models import Producto, Categoria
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

def listar_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'productos/categoria_list.html', {'categorias': categorias})

def crear_categoria(request):
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        if nombre:
            Categoria.objects.create(nombre=nombre)
            return redirect('productos:listar_categoria')
    return render(request, 'productos/categoria_form.html')


def eliminar_categoria(request, id):
    categoria = Categoria.objects.get(id=id)
    if request.method == "POST":
        categoria.delete()
        return redirect('productos:listar_categoria')
    return render(request, 'productos/categoria_confirm_delete.html', {'categoria': categoria})

def editar_categoria(request, id):
    categoria = Categoria.objects.get(id=id)
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        if nombre:
            categoria.nombre = nombre
            categoria.save()
            return redirect('productos:listar_categoria')
    return render(request, 'productos/categoria_form.html', {'categoria': categoria})   

def categoria_form(request, categoria=None):
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        if nombre:
            if categoria:
                categoria.nombre = nombre
                categoria.save()
            else:
                Categoria.objects.create(nombre=nombre)
            return redirect('productos:listar_categoria')
    return render(request, 'productos/categoria_form.html', {'categoria': categoria})


#__________________________________________________________________________
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

class ProductoListView(ListView):
    model = Producto
    template_name = 'productos/producto_list.html'
    context_object_name = "productos"
    ordering = ["-fecha_creacion", "-pk"]

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'productos/producto_detail.html'

class ProductoCreateView(CreateView):
    model = Producto
    template_name = 'productos/producto_form.html'
    fields = '__all__'
    success_url = reverse_lazy('productos:listar')

class ProductoUpdateView(UpdateView):
    model = Producto
    template_name = 'productos/producto_form.html'
    fields = '__all__'
    success_url = reverse_lazy('productos:listar')

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'productos/producto_confirm_delete.html'
    success_url = reverse_lazy('productos:listar')

