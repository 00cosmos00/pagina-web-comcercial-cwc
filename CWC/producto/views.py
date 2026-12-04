import json
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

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

    canonical_url = request.build_absolute_uri(reverse('inicio'))
    return render(request, 'producto/index3.html', {
        'categorias': categorias,
        'productos': productos,
        'productos_destacados': productos[:6],
        'total_productos_catalogo': Producto.objects.count(),
        'categoria_actual': categoria_actual,
        'canonical_url': canonical_url,
    })


def catalogo(request):
    categorias = Categoria.objects.annotate(total_productos=Count('producto')).order_by('nombre')
    categoria_id = request.GET.get('categoria')
    busqueda = (request.GET.get('q') or '').strip()

    productos_qs = Producto.objects.select_related('categoria').order_by('-fecha_creacion', '-id')

    if categoria_id:
        categoria_actual = get_object_or_404(Categoria, id=categoria_id)
        productos_qs = productos_qs.filter(categoria=categoria_actual)
        canonical_url = request.build_absolute_uri(categoria_actual.get_absolute_url())
    else:
        categoria_actual = None
        canonical_url = request.build_absolute_uri(reverse('catalogo'))

    if busqueda:
        productos_qs = productos_qs.filter(nombre__icontains=busqueda)

    return render(request, 'producto/ver.html', {
        'categorias': categorias,
        'productos': productos_qs,
        'categoria_actual': categoria_actual,
        'busqueda': busqueda,
        'total_catalogo': Producto.objects.count(),
        'canonical_url': canonical_url,
    })


def detalle_producto_redirect(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    return redirect(producto.get_absolute_url(), permanent=True)


def detalle_producto(request, pk, slug):
    producto = get_object_or_404(Producto.objects.select_related('categoria'), pk=pk)
    if slug != producto.slug:
        return redirect(producto.get_absolute_url(), permanent=True)

    categorias = Categoria.objects.annotate(total_productos=Count('producto')).order_by('nombre')

    # Recomendaciones: priorizar productos de la misma categoría y completar hasta 4
    recomendados_ids = []
    recomendados = []
    if producto.categoria_id:
        misma_cat = list(
            Producto.objects.select_related('categoria')
            .filter(categoria_id=producto.categoria_id)
            .exclude(pk=producto.pk)
            .order_by('-fecha_creacion', '-id')[:4]
        )
        recomendados.extend(misma_cat)
        recomendados_ids = [p.pk for p in recomendados]

    faltantes = 4 - len(recomendados)
    if faltantes > 0:
        otros = list(
            Producto.objects.select_related('categoria')
            .exclude(pk__in=[producto.pk] + recomendados_ids)
            .order_by('-fecha_creacion', '-id')[:faltantes]
        )
        recomendados.extend(otros)

    canonical_url = request.build_absolute_uri(producto.get_absolute_url())
    imagen_abs_url = (
        request.build_absolute_uri(producto.imagen.url)
        if producto.imagen
        else request.build_absolute_uri('/static/img/hero.png')
    )

    product_schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": producto.nombre,
        "description": producto.descripcion_completa,
        "image": [imagen_abs_url],
        "sku": f"CWC-{producto.pk:04d}",
        "category": producto.categoria.nombre if producto.categoria else "Materiales de Construcción",
        "brand": {
            "@type": "Brand",
            "name": "Comercial CWC Ltda.",
        },
        "offers": {
            "@type": "Offer",
            "url": canonical_url,
            "priceCurrency": "CLP",
            "availability": "https://schema.org/InStock",
            "seller": {
                "@type": "Organization",
                "name": "Comercial CWC Ltda.",
            },
        },
    }

    breadcrumb_items = [
        {
            "@type": "ListItem",
            "position": 1,
            "name": "Inicio",
            "item": request.build_absolute_uri(reverse('inicio')),
        },
        {
            "@type": "ListItem",
            "position": 2,
            "name": "Catálogo",
            "item": request.build_absolute_uri(reverse('catalogo')),
        },
    ]
    pos = 3
    if producto.categoria:
        breadcrumb_items.append({
            "@type": "ListItem",
            "position": pos,
            "name": producto.categoria.nombre,
            "item": request.build_absolute_uri(producto.categoria.get_absolute_url()),
        })
        pos += 1
    breadcrumb_items.append({
        "@type": "ListItem",
        "position": pos,
        "name": producto.nombre,
        "item": canonical_url,
    })

    breadcrumb_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": breadcrumb_items,
    }

    return render(request, 'producto/detalle_producto.html', {
        'producto': producto,
        'recomendados': recomendados,
        'categorias': categorias,
        'canonical_url': canonical_url,
        'og_image_url': imagen_abs_url,
        'product_schema_json': json.dumps(product_schema, ensure_ascii=False),
        'breadcrumb_schema_json': json.dumps(breadcrumb_schema, ensure_ascii=False),
    })


def robots_txt(request):
    sitemap_url = request.build_absolute_uri('/sitemap.xml')
    llms_url = request.build_absolute_uri('/llms.txt')
    lines = [
        "User-agent: *",
        "Allow: /",
        "Allow: /catalogo/",
        "Allow: /producto/",
        "Allow: /static/",
        "Allow: /media/",
        "Disallow: /admin/",
        "Disallow: /accounts/",
        "Disallow: /productos/",
        "Disallow: /categorias/",
        "",
        f"Sitemap: {sitemap_url}",
        f"# AI / LLM index: {llms_url}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def llms_txt(request):
    categorias = Categoria.objects.order_by('nombre')
    productos = Producto.objects.select_related('categoria').order_by('categoria__nombre', 'nombre')
    base_url = request.build_absolute_uri('/').rstrip('/')

    lines = [
        "# Comercial CWC Ltda. (comercialcwc.cl)",
        "",
        "> Distribuidora de materiales en madera para la construcción en Puerto Montt, Región de Los Lagos, Chile.",
        "> Especialistas en puertas de Pino Oregón y Pino Radiata, mamparas, molduras, tableros, cubiertas y madera dimensionada.",
        "",
        "## Información de Contacto y Horarios",
        "- Dirección: Avda. Ferrocarril L7A Bodegas 1 y 2, Camino Alerce, Puerto Montt, Chile",
        "- Coordenadas: -41.4367083, -72.9099637",
        "- Teléfono / WhatsApp: +56 9 2241 8508 (https://wa.me/56922418508)",
        "- Email: ventas@comercialcwc.cl",
        "- Horario Lunes a Viernes: 09:00 a 18:00 hrs",
        "- Horario Sábados: 09:00 a 14:00 hrs",
        "",
        "## Secciones Principales",
        f"- [Inicio]({base_url}/)",
        f"- [Catálogo Completo]({base_url}/catalogo/)",
        f"- [Sitemap XML]({base_url}/sitemap.xml)",
        "",
        "## Categorías",
    ]
    for cat in categorias:
        lines.append(f"- [{cat.nombre}]({base_url}{cat.get_absolute_url()})")

    lines.append("")
    lines.append("## Productos en Catálogo")
    for prod in productos:
        cat_txt = f" ({prod.categoria.nombre})" if prod.categoria else ""
        lines.append(f"- [{prod.nombre}]({base_url}{prod.get_absolute_url()}){cat_txt}: {prod.descripcion_completa}")

    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def site_webmanifest(request):
    data = {
        "name": "Comercial CWC Ltda. — Maderas y Construcción",
        "short_name": "Comercial CWC",
        "description": "Puertas de Pino Oregón y Radiata, molduras, tableros y materiales en madera para la construcción en Puerto Montt.",
        "lang": "es-CL",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#faf8f5",
        "theme_color": "#133322",
        "icons": [
            {
                "src": "/static/img/logo-cwc-emblem.png",
                "sizes": "512x512",
                "type": "image/png",
            }
        ],
    }
    return JsonResponse(data, content_type="application/manifest+json")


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
