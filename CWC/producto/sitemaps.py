from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Categoria, Producto


class StaticViewSitemap(Sitemap):
    protocol = 'https'
    changefreq = 'weekly'

    def items(self):
        return ['inicio', 'catalogo']

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return 1.0 if item == 'inicio' else 0.9


class CategoriaSitemap(Sitemap):
    protocol = 'https'
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Categoria.objects.order_by('id')

    def lastmod(self, obj):
        return obj.fecha_creacion

    def location(self, obj):
        return obj.get_absolute_url()


class ProductoSitemap(Sitemap):
    protocol = 'https'
    changefreq = 'weekly'
    priority = 0.85

    def items(self):
        return Producto.objects.select_related('categoria').order_by('-fecha_creacion', '-id')

    def lastmod(self, obj):
        return obj.fecha_creacion

    def location(self, obj):
        return obj.get_absolute_url()
