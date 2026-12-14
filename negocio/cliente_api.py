"""Transporte HTTP compartido: timeout y errores explícitos, sin reintentar escrituras."""
import requests

TIMEOUT = (5, 20)


class ErrorAPI(Exception):
    """Fallo de conexión, HTTP o respuesta que la interfaz puede mostrar."""


def solicitar(metodo, url, datos=None):
    opciones = {'timeout': TIMEOUT}
    if datos is not None:
        opciones['json'] = datos
    try:
        respuesta = requests.request(metodo, url, **opciones)
    except requests.Timeout as error:
        raise ErrorAPI('La API tardó demasiado en responder. Intente nuevamente.') from error
    except requests.RequestException as error:
        raise ErrorAPI('No se pudo conectar con la API. Revise su conexión.') from error
    if not 200 <= respuesta.status_code < 300:
        detalle = 'Recurso no encontrado.' if respuesta.status_code == 404 else 'La API rechazó la solicitud.'
        raise ErrorAPI(f'{detalle} HTTP {respuesta.status_code}.')
    if not respuesta.content:
        return None
    try:
        return respuesta.json()
    except ValueError as error:
        raise ErrorAPI('La API devolvió una respuesta que no es JSON válido.') from error
