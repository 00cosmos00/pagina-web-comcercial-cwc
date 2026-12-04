from pathlib import Path
from django.conf import settings
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from producto.models import Categoria, Producto


SEED_CATALOG = {
    "Puertas Pino Oregón": [
        ("Puerta Pino Oregón 6 Vidrios", "Puerta_Oregon_6_vidrios.png"),
        ("Puerta Aurora 6 Vidrios Oregón", "Puerta_Aurora_6_Vidrios_IGKC1Rl.png"),
        ("Puerta Aurora Sólida Pino Oregón", "Puerta_Aurora_Oregón.png"),
        ("Puerta Trancura Pino Oregón", "Puerta_Trancura_Oregón.png"),
        ("Puerta 5 Paneles Pino Oregón", "Puerta_5__Paneles_Oregón.png"),
        ("Puerta 2 Paneles Pino Oregón", "Puerta_2__Paneles_Oregón.png"),
        ("Puerta Turquesa Pino Oregón", "Turquesa_Oregon2.png"),
        ("Puerta Granero Rústica", "Puerta_granero.png"),
    ],
    "Puertas Pino Radiata y Mamparas": [
        ("Puerta 2 Paneles Radiata", "Puerta_2_Paneles.png"),
        ("Puerta 4 Paneles Pino Radiata", "Puerta_4_Paneles_Radiata.png"),
        ("Puerta 8 Paneles Pino Radiata", "Puerta_8_Paneles_Radiata.png"),
        ("Puerta Milenium Pino Radiata", "Puerta_Milenium_Radiata.png"),
        ("Puerta Victoria Pino Radiata", "Puerta_Victoria_Radiata.png"),
        ("Puerta Tablonada Pino Radiata", "Puerta_Tablonada_Radiata.png"),
        ("Puerta Turquesa Radiata", "Puerta_Turquesa.png"),
        ("Puerta Coyhaique Pino Radiata", "Puerta_Coyahique_Radiata.png"),
        ("Mampara Pino Radiata", "Mampara_Pino_Radiata.png"),
        ("Mampara Pino Radiata 10 Vidrios", "Mampara_Pino_Radiata_10_Vidrios.png"),
        ("Mampara 10 Vidrios Clásica", "mampara_10_vidrio.png"),
    ],
    "Tableros y Cubiertas": [
        ("Tablero Pino Oregón 20x600x1200 mm", "Tablero_Pino_Oregón_20x600x1200_WbZimlj.png"),
        ("Tablero Pino Oregón 20x600x2000 mm", "Tablero_Pino_Oregón_20x600x2000.png"),
        ("Tablero Pino Oregón 200x600x1600 mm", "Tablero_Pino_Oregón_200x600x1600_GL9HphJ.png"),
        ("Tablero Pino Oregón 20x800x2000 mm", "20x800x2000.png"),
        ("Tablero Pino Oregón 45x900x2000 mm", "Tablero_Pino_Oregón_45x900x2000_2.png"),
        ("Cubierta Pino Oregón 40x1000x2400 mm", "40x1000x2400.png"),
        ("Tablero Madera Acacia 20x600x1200 mm", "Tablero_Madera_Acacia_20x600x1200.png"),
    ],
    "Molduras y Guardapolvos": [
        ("Guardapolvo 13x68 mm", "Guardapolvo_13x68.jpg"),
        ("Guardapolvo 13x43 mm", "13x43.jpg"),
        ("Guardapolvo Chaflán Cantería", "Guardapolvo_Chaflan_-Canteria_mcKTMD1.jpg"),
        ("Pilastra 13x68 mm", "Pilastra_13x68.jpg"),
        ("Rodón 19x19 mm", "Rodon_19x19_XycHhvU.jpg"),
    ],
    "Madera Dimensionada": [
        ('Pino Dimensionado 2x5"', "2x5.png"),
        ('Pino Dimensionado 2x6"', "2x6_34Iy7n4.png"),
        ('Pino Dimensionado 2x8"', "2x8.png"),
        ('Pino Dimensionado 2x10"', "2x10_RWveB9w.png"),
        ("Pino Dimensionado 2x6x4 m", "2x6x4.png"),
        ("Pino Dimensionado 2x6x5 m", "2x6x5.png"),
        ("Viga Cepillada 30x68x5400 mm", "30x68x5.400.png"),
        ("Viga Cepillada 30x90x5400 mm", "30x90x5.400.png"),
    ],
}


class Command(BaseCommand):
    help = "Carga datos locales de demostración usando las imágenes existentes en media/productos."

    def handle(self, *args, **options):
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "ventas@comercialcwc.cl", "cwc2026local")
            self.stdout.write(self.style.SUCCESS("Usuario admin local creado (admin / cwc2026local)."))

        media_dir = Path(settings.MEDIA_ROOT) / "productos"
        available = {p.name for p in media_dir.iterdir() if p.is_file()} if media_dir.exists() else set()

        created = 0
        for cat_name, items in SEED_CATALOG.items():
            cat, _ = Categoria.objects.get_or_create(nombre=cat_name)
            for prod_name, filename in items:
                if Producto.objects.filter(nombre=prod_name).exists():
                    continue
                if filename in available:
                    Producto.objects.create(nombre=prod_name, categoria=cat, imagen=f"productos/{filename}")
                    created += 1

        self.stdout.write(self.style.SUCCESS(f"Catálogo local listo ({Producto.objects.count()} productos)."))
