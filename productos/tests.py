from decimal import Decimal
from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Producto


class CrearProductoTests(TestCase):
    def setUp(self):
        self.categoria = Categoria.objects.create(nombre='Alimentos')
        self.datos = {
            'nombre': 'Producto',
            'precio': '10.50',
            'descripcion': 'Descripción',
            'stock': '3',
        }

    def test_crea_producto_con_categoria(self):
        response = self.client.post(
            reverse('productos:crear'),
            {**self.datos, 'categoria': self.categoria.pk},
        )

        self.assertRedirects(response, reverse('productos:crear'))
        self.assertEqual(Producto.objects.get().categoria, self.categoria)

    def test_categoria_es_obligatoria(self):
        response = self.client.post(reverse('productos:crear'), self.datos)

        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'categoria', 'This field is required.')
        self.assertFalse(Producto.objects.exists())

    def test_categoria_inexistente_no_se_guarda(self):
        response = self.client.post(
            reverse('productos:crear'),
            {**self.datos, 'categoria': self.categoria.pk + 1},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('categoria', response.context['form'].errors)
        self.assertFalse(Producto.objects.exists())


class SeedTests(TestCase):
    def test_crea_productos_con_sus_categorias(self):
        call_command('seed', stdout=StringIO())

        self.assertEqual(Producto.objects.count(), 15)
        self.assertSetEqual(
            set(Categoria.objects.values_list('nombre', flat=True)),
            {'Alimentación', 'Hoga', 'Perfumeria'},
        )
        for categoria in Categoria.objects.all():
            self.assertEqual(Producto.objects.filter(categoria=categoria).count(), 5)
        producto = Producto.objects.get(nombre='Arroz integral 1 kg')
        self.assertEqual(producto.categoria.nombre, 'Alimentación')
        self.assertEqual(producto.precio, Decimal('2.45'))
        self.assertEqual(producto.stock, 80)
        for producto in Producto.objects.all():
            producto.full_clean()

    def test_repetir_seed_no_duplica_ni_sobrescribe_datos(self):
        categoria = Categoria.objects.create(nombre='Otra')
        existente = Producto.objects.create(
            nombre='Producto existente',
            categoria=categoria,
            precio=Decimal('5.00'),
            descripcion='Conservar',
            stock=2,
        )
        call_command('seed', stdout=StringIO())
        producto = Producto.objects.get(nombre='Arroz integral 1 kg')
        producto.stock = 1
        producto.save(update_fields=['stock'])

        call_command('seed', stdout=StringIO())

        self.assertEqual(Categoria.objects.count(), 4)
        self.assertEqual(Producto.objects.count(), 16)
        producto.refresh_from_db()
        existente.refresh_from_db()
        self.assertEqual(producto.stock, 1)
        self.assertEqual(existente.descripcion, 'Conservar')
        self.assertEqual(existente.categoria, categoria)
