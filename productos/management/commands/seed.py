from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from productos.models import Categoria, Producto


class Command(BaseCommand):
    help = (
        "Crea tres categorias y 15 productos de ejemplo. "
        "Puede repetirse sin duplicar ni sobrescribir datos existentes."
    )

    @transaction.atomic
    def handle(self, *args, **options):
        catalogo = {
            "Alimentación": [
                ("Arroz integral 1 kg", "2.45", "Arroz integral de grano largo.", 80),
                ("Aceite de oliva 1 L", "8.90", "Aceite de oliva virgen extra.", 35),
                ("Espaguetis 500 g", "1.65", "Pasta de trigo duro.", 100),
                ("Cafe molido 250 g", "3.95", "Cafe tostado y molido.", 45),
                ("Galletas de avena 300 g", "2.30", "Galletas crujientes de avena.", 60),
            ],
            "Hoga": [
                ("Juego de vasos", "12.90", "Seis vasos de vidrio de 300 ml.", 25),
                ("Toalla de algodon", "9.50", "Toalla suave de 70 x 140 cm.", 40),
                ("Sarten 24 cm", "19.95", "Sarten de aluminio antiadherente.", 18),
                ("Organizador de cocina", "7.80", "Organizador para utensilios.", 30),
                ("Cojin decorativo", "11.25", "Cojin de 45 x 45 cm con funda.", 22),
            ],
            "Perfumeria": [
                ("Perfume floral 100 ml", "24.90", "Fragancia floral suave.", 20),
                ("Champu hidratante 400 ml", "4.75", "Champu para uso frecuente.", 55),
                ("Gel de ducha 750 ml", "3.20", "Gel de ducha de aroma fresco.", 70),
                ("Crema de manos 75 ml", "2.95", "Crema hidratante con aloe vera.", 48),
                ("Desodorante 50 ml", "2.60", "Desodorante roll-on de aroma suave.", 65),
            ],
        }
        categorias_creadas = 0
        productos_creados = 0
        for nombre_categoria, productos in catalogo.items():
            categoria, creada = Categoria.objects.get_or_create(nombre=nombre_categoria)
            categorias_creadas += int(creada)
            for nombre, precio, descripcion, stock in productos:
                producto, creado = Producto.objects.get_or_create(
                    nombre=nombre,
                    categoria=categoria,
                    defaults={
                        "precio": Decimal(precio),
                        "descripcion": descripcion,
                        "stock": stock,
                    },
                )
                if creado:
                    producto.full_clean()
                productos_creados += int(creado)
        self.stdout.write(
            self.style.SUCCESS(
                f"Categorias creadas: {categorias_creadas}. "
                f"Productos creados: {productos_creados}."
            )
        )
