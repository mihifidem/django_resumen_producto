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
