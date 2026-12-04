from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return f"{reverse('catalogo')}?categoria={self.pk}"


class Producto(models.Model):
    nombre = models.CharField(max_length=200)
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
        if 'radiata' in texto:
            return 'Pino Radiata Seco'
        if 'acacia' in texto:
            return 'Madera de Acacia Natural'
        return 'Madera Seleccionada para Construcción'

    @property
    def uso_recomendado(self) -> str:
        texto = f"{self.nombre} {self.categoria.nombre if self.categoria else ''}".lower()
        if 'mampara' in texto:
            return 'Accesos interiores, divisiones luminosas y recibidores'
        if 'puerta' in texto and ('oregón' in texto or 'oregon' in texto or 'exterior' in texto):
            return 'Acceso principal, fachadas y espacios interiores de carácter noble'
        if 'puerta' in texto:
            return 'Dormitorios, oficinas, pasillos e interiores residenciales'
        if 'tablero' in texto or 'cubierta' in texto:
            return 'Mesas de comedor, mesones de cocina, cubiertas, peldaños y mueblería'
        if 'guardapolvo' in texto or 'pilastra' in texto or 'rodón' in texto or 'rodon' in texto or 'moldura' in texto:
            return 'Terminaciones finas de muros, marcos de puertas, pisos y encuentros'
        return 'Estructuras, tabiquería, carpintería y proyectos de construcción en general'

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
