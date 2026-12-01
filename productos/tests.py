from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Producto


class PresentacionTests(TestCase):
    def setUp(self):
        self.categoria = Categoria.objects.create(nombre='Hogar')
        self.producto = Producto.objects.create(
            nombre='Producto <especial>',
            precio=Decimal('19.95'),
            descripcion='Primera linea.\nSegunda linea.',
            stock=8,
            categoria=self.categoria,
        )

    def test_listados_y_detalles_con_datos_reales(self):
        for ruta in ('listar', 'listar2'):
            with self.subTest(ruta=ruta):
                response = self.client.get(reverse(f'productos:{ruta}'))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, 'productos/base.html')
                self.assertContains(response, 'css/tech.css')
                self.assertContains(response, 'Producto &lt;especial&gt;')
                self.assertContains(response, 'Hogar')
                self.assertContains(response, '19.95')
                self.assertContains(response, '8 uds.')
                self.assertContains(response, 'Sin imagen')
        for ruta, argumento in (('detalle', 'id'), ('detalle2', 'pk')):
            with self.subTest(ruta=ruta):
                response = self.client.get(
                    reverse(f'productos:{ruta}', kwargs={argumento: self.producto.pk})
                )
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'Producto &lt;especial&gt;')
                self.assertContains(response, 'Hogar')
                self.assertContains(response, 'Segunda linea.')
        self.producto.imagen = 'productos/ejemplo.jpg'
        self.producto.save(update_fields=['imagen'])
        response = self.client.get(
            reverse('productos:detalle', kwargs={'id': self.producto.pk})
        )
        self.assertContains(response, self.producto.imagen.url)
        self.assertNotContains(response, 'Sin imagen')

    def test_estados_vacios(self):
        self.producto.delete()
        self.categoria.delete()
        response = self.client.get(reverse('productos:listar'))
        self.assertContains(response, 'Tu catálogo empieza aquí')
        response = self.client.get(reverse('productos:listar_categoria'))
        self.assertContains(response, 'Aún no hay categorías.')

    def test_formularios_conservan_campos_errores_y_guardado(self):
        for ruta in ('crear', 'crear2'):
            with self.subTest(ruta=ruta):
                response = self.client.post(reverse(f'productos:{ruta}'), {})
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'role="alert"')
                self.assertContains(response, 'name="csrfmiddlewaretoken"')
                self.assertContains(response, 'enctype="multipart/form-data"')
                self.assertContains(response, 'id="id_nombre_error"')
                for campo in ('nombre', 'precio', 'descripcion', 'stock', 'imagen', 'categoria'):
                    self.assertContains(response, f'name="{campo}"')
        response = self.client.post(reverse('productos:crear'), {
            'nombre': 'Nuevo producto',
            'precio': '4.50',
            'descripcion': 'Descripcion nueva',
            'stock': '3',
            'categoria': self.categoria.pk,
        })
        self.assertRedirects(response, reverse('productos:listar'))
        self.assertEqual(
            Producto.objects.get(nombre='Nuevo producto').categoria, self.categoria
        )
        for ruta, argumento in (('editar', 'id'), ('editar2', 'pk')):
            with self.subTest(ruta=ruta):
                response = self.client.get(
                    reverse(f'productos:{ruta}', kwargs={argumento: self.producto.pk})
                )
                self.assertContains(response, 'Editar producto')
                self.assertContains(response, 'value="Producto &lt;especial&gt;"')

    def test_categorias_y_confirmaciones(self):
        for ruta in ('listar_categoria', 'crear_categoria'):
            with self.subTest(ruta=ruta):
                response = self.client.get(reverse(f'productos:{ruta}'))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, 'productos/base.html')
        for ruta in ('editar_categoria', 'eliminar_categoria'):
            with self.subTest(ruta=ruta):
                response = self.client.get(
                    reverse(f'productos:{ruta}', kwargs={'id': self.categoria.pk})
                )
                self.assertContains(response, 'Hogar')
                self.assertContains(response, 'name="csrfmiddlewaretoken"')
                self.assertContains(response, reverse('productos:listar_categoria'))
        for ruta, argumento in (('eliminar', 'id'), ('eliminar2', 'pk')):
            with self.subTest(ruta=ruta):
                response = self.client.get(
                    reverse(f'productos:{ruta}', kwargs={argumento: self.producto.pk})
                )
                self.assertContains(response, 'Producto &lt;especial&gt;')
                self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertTrue(Producto.objects.filter(pk=self.producto.pk).exists())