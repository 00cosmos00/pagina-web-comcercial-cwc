from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return f"{reverse('catalogo')}?categoria={self.pk}"


class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    descripcion = models.TextField(blank=True, null=True)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.nombre

    @property
    def slug(self) -> str:
        base = slugify(self.nombre)
        return base if base else f"producto-{self.pk}"

    def get_absolute_url(self) -> str:
        return reverse('detalle_producto', kwargs={'pk': self.pk, 'slug': self.slug})

    @property
    def tipo_madera(self) -> str:
        texto = f"{self.nombre} {self.categoria.nombre if self.categoria else ''}".lower()
        if 'oregón' in texto or 'oregon' in texto:
            return 'Pino Oregón Seleccionado'
        if 'acacia' in texto:
            return 'Madera Dura de Acacia Natural'
        if 'cedro' in texto:
            return 'Terminación en Madera Cedro'
        if 'terciado' in texto:
            return 'Terciado Estructural Seleccionado'
        if 'radiata' in texto:
            return 'Pino Radiata Seco en Cámara'
        return 'Madera Seleccionada para Construcción'

    @property
    def uso_recomendado(self) -> str:
        texto = f"{self.nombre} {self.categoria.nombre if self.categoria else ''}".lower()
        if 'mampara' in texto:
            return 'Accesos interiores luminosos, recibidores y separaciones de ambientes'
        if 'puerta interior' in texto or (self.categoria and 'interior' in self.categoria.nombre.lower()):
            return 'Dormitorios, oficinas, pasillos y recintos interiores residenciales'
        if 'granero' in texto:
            return 'Sistemas corredizos a la vista para salas de estar, quinchos y dormitorios'
        if 'puerta' in texto:
            return 'Accesos principales, fachadas protegidas y proyectos residenciales de alto estándar'
        if 'cubierta' in texto or 'tablero' in texto:
            return 'Mesas de comedor, mesones de cocina, islas, escritorios y mueblería a medida'
        if 'panel' in texto:
            return 'Repisas, muebles, frentes de clóset, escaleras y proyectos de carpintería'
        if 'marco' in texto:
            return 'Instalación y montaje estructural de puertas interiores, exteriores y mamparas'
        if 'traslapo' in texto or 'revestimiento' in texto or 'frizo' in texto:
            return 'Revestimiento de muros interiores, cielos, aleros y fachadas en madera'
        if any(k in texto for k in ('guardapolvo', 'pilastra', 'rodón', 'rodon', 'esquinero', 'moldura')):
            return 'Terminaciones finas en encuentros piso-muro, marcos de puertas y aristas'
        return 'Estructuras a la vista, vigas, tabiquería y carpintería de obra en general'

    @property
    def descripcion_completa(self) -> str:
        if self.descripcion and self.descripcion.strip():
            return self.descripcion.strip()

        cat_label = self.categoria.nombre if self.categoria else 'Materiales en Madera'
        return (
            f"{self.nombre} perteneciente a nuestra línea de {cat_label} en Comercial CWC Ltda. "
            f"Elaborado en {self.tipo_madera.lower()}, ofrece excelente estabilidad dimensional, "
            f"veta natural definida y superficie lista para aplicar barniz, protector o pintura según los requerimientos de tu obra. "
            f"Ideal para {self.uso_recomendado.lower()}, disponible con atención directa en nuestras bodegas de Camino Alerce, Puerto Montt."
        )
