"""Operaciones de negocio para albums; los datos se reciben como diccionario."""
from negocio import servicio_recursos as servicio


def get_albums():
    return servicio.obtener_todos('albums')


def get_album_by_id(identificador):
    return servicio.obtener_por_id('albums', identificador)


def post_albums(datos):
    return servicio.crear('albums', datos)


def update_album(identificador, datos):
    return servicio.actualizar('albums', identificador, datos)


def delete_album(identificador):
    return servicio.eliminar('albums', identificador)
