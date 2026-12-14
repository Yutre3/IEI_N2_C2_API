"""Pruebas sin red de contratos HTTP, validación y navegación."""
import importlib
import io
import unittest
from unittest.mock import Mock, patch

import requests
from auxiliares.recursos import CAMPOS, LIMITES, RELACIONES, asignar_anidado
from negocio.cliente_api import ErrorAPI, solicitar
from negocio import servicio_recursos as servicio
from presentación.menu_api import menu_principal
from presentación.presentacion_recursos import solicitar_datos, mostrar


def datos_ejemplo(recurso):
    datos = {}
    especiales = {'userId': 1, 'postId': 1, 'albumId': 1, 'completed': False,
                  'email': 'persona@example.com', 'url': 'https://example.com/foto',
                  'thumbnailUrl': 'https://example.com/mini',
                  'address.geo.lat': '-33.4', 'address.geo.lng': '-70.6'}
    for campo in CAMPOS[recurso]:
        asignar_anidado(datos, campo, especiales.get(campo, 'Ejemplo'))
    return datos


def respuesta(datos, codigo=200, contenido=b'json'):
    return Mock(status_code=codigo, content=contenido, json=Mock(return_value=datos))


class ContratosHTTP(unittest.TestCase):
    @patch('negocio.cliente_api.requests.request')
    def test_crud_seis_recursos(self, http):
        for recurso in CAMPOS:
            with self.subTest(recurso=recurso):
                datos = datos_ejemplo(recurso)
                objeto = dict(datos, id=1)
                base = f'https://jsonplaceholder.typicode.com/{recurso}'
                http.return_value = respuesta([objeto])
                self.assertEqual(servicio.obtener_todos(recurso), [objeto])
                http.assert_called_with('GET', base, timeout=(5, 20))
                http.return_value = respuesta(objeto)
                self.assertEqual(servicio.obtener_por_id(recurso, 1), objeto)
                http.assert_called_with('GET', base + '/1', timeout=(5, 20))
                http.return_value = respuesta(objeto, 201)
                self.assertEqual(servicio.crear(recurso, datos), objeto)
                http.assert_called_with('POST', base, timeout=(5, 20), json=datos)
                http.return_value = respuesta(objeto, 202)
                self.assertEqual(servicio.actualizar(recurso, 1, datos), objeto)
                http.assert_called_with('PUT', base + '/1', timeout=(5, 20), json=datos)
                http.return_value = respuesta(None, 204, b'')
                self.assertIsNone(servicio.eliminar(recurso, 1))
                http.assert_called_with('DELETE', base + '/1', timeout=(5, 20))

    @patch('negocio.cliente_api.requests.request')
    def test_relaciones(self, http):
        http.return_value = respuesta([{'id': 1}])
        for recurso, destinos in RELACIONES.items():
            for destino in destinos:
                servicio.obtener_relacionados(recurso, 1, destino)
                http.assert_called_with('GET', f'https://jsonplaceholder.typicode.com/{recurso}/1/{destino}', timeout=(5, 20))
        with self.assertRaises(ValueError):
            servicio.obtener_relacionados('posts', 1, 'photos')

    @patch('negocio.cliente_api.requests.request')
    def test_errores_http_y_red(self, http):
        for codigo in (301, 400, 404, 429, 500):
            http.return_value = respuesta({}, codigo)
            with self.subTest(codigo=codigo), self.assertRaisesRegex(ErrorAPI, str(codigo)):
                solicitar('GET', 'https://example.com')
        for error in (requests.Timeout(), requests.ConnectionError()):
            http.side_effect = error
            with self.assertRaises(ErrorAPI):
                solicitar('GET', 'https://example.com')
        http.side_effect = None
        http.return_value = respuesta({})
        http.return_value.json.side_effect = ValueError('JSON inválido')
        with self.assertRaisesRegex(ErrorAPI, 'JSON'):
            solicitar('GET', 'https://example.com')

    @patch('negocio.cliente_api.requests.request')
    def test_respuestas_inesperadas(self, http):
        for datos in (None, {}, 'texto', [1]):
            http.return_value = respuesta(datos)
            with self.assertRaises(ErrorAPI):
                servicio.obtener_todos('posts')
        for datos in (None, {}, [], 'texto'):
            http.return_value = respuesta(datos)
            with self.assertRaises(ErrorAPI):
                servicio.obtener_por_id('posts', 1)
        http.return_value = respuesta([])
        self.assertEqual(servicio.obtener_todos('posts'), [])

    @patch('negocio.cliente_api.requests.request')
    def test_datos_invalidos_no_envian_solicitud(self, http):
        for recurso, limite in LIMITES.items():
            for identificador in (-1, 0, limite + 1, True, '1'):
                for operacion in (servicio.obtener_por_id, servicio.eliminar):
                    with self.assertRaises(ValueError):
                        operacion(recurso, identificador)
            with self.assertRaises(ValueError):
                servicio.crear(recurso, {})
        for campo, valor in [('userId', 999), ('completed', 'false'), ('title', ' '),
                             ('email', 'sin-arroba'), ('url', 'ftp://example.com'),
                             ('address.geo.lat', 'nan'), ('address.geo.lng', '181')]:
            with self.assertRaises(ValueError):
                servicio.validar_campo(campo, valor)
        http.assert_not_called()


class Consola(unittest.TestCase):
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_menu_todos_los_recursos(self, salida):
        entradas = [valor for n in range(1, 7) for valor in (str(n), '6')] + ['0']
        with patch('builtins.input', side_effect=entradas):
            menu_principal()
        for recurso in CAMPOS:
            self.assertIn(f'Operaciones de {recurso}', salida.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_error_no_cierra_menu(self, salida):
        with patch('builtins.input', side_effect=['2', '1', '6', '0']), patch.object(servicio, 'obtener_todos', side_effect=ErrorAPI('Sin red')):
            menu_principal()
        self.assertIn('Sin red', salida.getvalue())
        self.assertEqual(salida.getvalue().count('=== Menú principal ==='), 2)

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_booleano_y_validacion(self, salida):
        with patch('builtins.input', side_effect=['999', 'a', '1', '', 'Tarea', 'quizás', 'no']):
            self.assertEqual(solicitar_datos('todos'), {'userId': 1, 'title': 'Tarea', 'completed': False})

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_usuario_anidado(self, salida):
        entradas = ['Ana', 'ana', 'ana@example.com', 'Calle', 'Depto', 'Santiago',
                    '123', '-33', '-70', '123456', 'example.com', 'Empresa', 'Frase', 'Actividad']
        with patch('builtins.input', side_effect=entradas):
            datos = solicitar_datos('users')
        self.assertEqual(datos['address']['geo'], {'lat': '-33', 'lng': '-70'})
        self.assertEqual(datos['company']['name'], 'Empresa')
        mostrar('users', [dict(datos, id=1)])
        self.assertIn('address.geo.lat', salida.getvalue())

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_paginacion_cancelable(self, salida):
        with patch('builtins.input', return_value='q') as entrada:
            mostrar('photos', [dict(datos_ejemplo('photos'), id=n) for n in range(1, 51)])
        entrada.assert_called_once()
        self.assertIn('1-20 de 50', salida.getvalue())
        self.assertNotIn('21-40', salida.getvalue())

    def test_importar_main_no_pide_entrada(self):
        with patch('builtins.input') as entrada:
            importlib.import_module('main')
        entrada.assert_not_called()


if __name__ == '__main__':
    unittest.main()
