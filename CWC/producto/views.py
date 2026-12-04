from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404

from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm


def inicio(request):
    categorias = Categoria.objects.annotate(total_productos=Count('producto')).order_by('nombre')
    categoria_id = request.GET.get('categoria')

    productos_qs = Producto.objects.select_related('categoria').order_by('-fecha_creacion', '-id')
    if categoria_id:
        categoria_actual = get_object_or_404(Categoria, id=categoria_id)
        productos = productos_qs.filter(categoria=categoria_actual)
    else:
        categoria_actual = None
        productos = productos_qs

    return render(request, 'producto/index3.html', {
        'categorias': categorias,
        'productos': productos,
        'productos_destacados': productos[:6],
        'total_productos_catalogo': Producto.objects.count(),
        'categoria_actual': categoria_actual,
    })


def catalogo(request):
    categorias = Categoria.objects.annotate(total_productos=Count('producto')).order_by('nombre')
    categoria_id = request.GET.get('categoria')
    busqueda = (request.GET.get('q') or '').strip()

    productos_qs = Producto.objects.select_related('categoria').order_by('-fecha_creacion', '-id')

    if categoria_id:
        categoria_actual = get_object_or_404(Categoria, id=categoria_id)
        productos_qs = productos_qs.filter(categoria=categoria_actual)
    else:
        categoria_actual = None

    if busqueda:
        productos_qs = productos_qs.filter(nombre__icontains=busqueda)

    return render(request, 'producto/ver.html', {
        'categorias': categorias,
        'productos': productos_qs,
        'categoria_actual': categoria_actual,
        'busqueda': busqueda,
        'total_catalogo': Producto.objects.count(),
    })


@login_required
def lista_categorias(request):
    categorias = Categoria.objects.annotate(total_productos=Count('producto')).order_by('nombre')
    categoria_form = CategoriaForm()

    if request.method == 'POST':
        categoria_form = CategoriaForm(request.POST)
        if categoria_form.is_valid():
            nueva = categoria_form.save()
            messages.success(request, f'Categoría «{nueva.nombre}» creada correctamente.')
            return redirect('lista_categorias')
        messages.error(request, 'No se pudo guardar la categoría. Verifica si ya existe.')

    return render(request, 'producto/lista_categorias.html', {
        'categorias': categorias,
        'categoria_form': categoria_form,
    })


@login_required
def editar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, f'Categoría actualizada a «{categoria.nombre}».')
        else:
            messages.error(request, 'Nombre de categoría inválido o duplicado.')
    return redirect('lista_categorias')


@login_required
def eliminar_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        nombre = categoria.nombre
        categoria.delete()
        messages.success(request, f'Categoría «{nombre}» eliminada.')
    return redirect('lista_categorias')


@login_required
def lista_productos(request):
    productos = Producto.objects.select_related('categoria').order_by('-fecha_creacion', '-id')
    categorias = Categoria.objects.annotate(total_productos=Count('producto')).order_by('nombre')
    return render(request, 'producto/lista_productos.html', {
        'productos': productos,
        'categorias': categorias,
    })


@login_required
def agregar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'Producto «{producto.nombre}» agregado al catálogo.')
            return redirect('lista_productos')
        messages.error(request, 'Por favor revisa los campos del formulario.')
    else:
        form = ProductoForm()
    return render(request, 'producto/agregar_producto.html', {
        'form': form,
        'modo_edicion': False,
    })


@login_required
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f'Producto «{producto.nombre}» actualizado correctamente.')
            return redirect('lista_productos')
        messages.error(request, 'Por favor revisa los campos del formulario.')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'producto/agregar_producto.html', {
        'form': form,
        'producto': producto,
        'modo_edicion': True,
    })


@login_required
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'Producto «{nombre}» eliminado del catálogo.')
    return redirect('lista_productos')
