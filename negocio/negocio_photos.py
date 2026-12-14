"""Operaciones de negocio para photos; los datos se reciben como diccionario."""
from negocio import servicio_recursos as servicio


def get_photos():
    return servicio.obtener_todos('photos')


def get_photo_by_id(identificador):
    return servicio.obtener_por_id('photos', identificador)


def post_photos(datos):
    return servicio.crear('photos', datos)


def update_photo(identificador, datos):
    return servicio.actualizar('photos', identificador, datos)


def delete_photo(identificador):
    return servicio.eliminar('photos', identificador)
