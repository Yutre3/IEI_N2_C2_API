"""CRUD y relaciones para los seis recursos, independiente de la consola."""
import math
import re
from urllib.parse import urlparse

from auxiliares.recursos import CAMPOS, LIMITES, REFERENCIAS, RELACIONES, URLS, valor_anidado
from negocio.cliente_api import ErrorAPI, solicitar


def validar_id(recurso, identificador):
    if type(identificador) is not int or not 1 <= identificador <= LIMITES[recurso]:
        raise ValueError(f'El ID de {recurso} debe estar entre 1 y {LIMITES[recurso]}.')
    return identificador


def validar_campo(campo, valor):
    if campo in REFERENCIAS:
        validar_id(REFERENCIAS[campo], valor)
    elif campo == 'completed':
        if type(valor) is not bool:
            raise ValueError('completed debe ser un booleano (sí/no).')
    else:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f'{campo} no puede estar vacío.')
        if campo == 'email' and not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', valor):
            raise ValueError('Ingrese un correo válido.')
        if campo in ('url', 'thumbnailUrl'):
            url = urlparse(valor)
            if url.scheme not in ('http', 'https') or not url.netloc:
                raise ValueError(f'{campo} debe ser una URL http o https.')
        if campo in ('address.geo.lat', 'address.geo.lng'):
            try:
                coordenada = float(valor)
            except ValueError as error:
                raise ValueError(f'{campo} debe ser una coordenada numérica.') from error
            limite = 90 if campo.endswith('lat') else 180
            if not math.isfinite(coordenada) or not -limite <= coordenada <= limite:
                raise ValueError(f'{campo} debe estar entre {-limite} y {limite}.')


def validar_datos(recurso, datos):
    if not isinstance(datos, dict):
        raise ValueError('Los datos deben ser un objeto JSON.')
    for campo in CAMPOS[recurso]:
        validar_campo(campo, valor_anidado(datos, campo))


def _lista(datos):
    if not isinstance(datos, list) or any(not isinstance(item, dict) for item in datos):
        raise ErrorAPI('La API no devolvió una lista de objetos válida.')
    return datos


def _objeto(datos):
    if not isinstance(datos, dict) or not datos:
        raise ErrorAPI('La API no devolvió un objeto válido.')
    return datos


def obtener_todos(recurso):
    return _lista(solicitar('GET', URLS[recurso]))


def obtener_por_id(recurso, identificador):
    validar_id(recurso, identificador)
    return _objeto(solicitar('GET', f'{URLS[recurso]}/{identificador}'))


def crear(recurso, datos):
    validar_datos(recurso, datos)
    return solicitar('POST', URLS[recurso], datos)


def actualizar(recurso, identificador, datos):
    validar_id(recurso, identificador)
    validar_datos(recurso, datos)
    return solicitar('PUT', f'{URLS[recurso]}/{identificador}', datos)


def eliminar(recurso, identificador):
    validar_id(recurso, identificador)
    return solicitar('DELETE', f'{URLS[recurso]}/{identificador}')


def obtener_relacionados(recurso, identificador, destino):
    validar_id(recurso, identificador)
    if destino not in RELACIONES.get(recurso, ()):
        raise ValueError(f'No existe una relación de {recurso} a {destino}.')
    return _lista(solicitar('GET', f'{URLS[recurso]}/{identificador}/{destino}'))
