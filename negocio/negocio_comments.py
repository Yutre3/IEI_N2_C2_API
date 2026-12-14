"""Operaciones de negocio para comments; los datos se reciben como diccionario."""
from negocio import servicio_recursos as servicio


def get_comments():
    return servicio.obtener_todos('comments')


def get_comment_by_id(identificador):
    return servicio.obtener_por_id('comments', identificador)


def post_comments(datos):
    return servicio.crear('comments', datos)


def update_comment(identificador, datos):
    return servicio.actualizar('comments', identificador, datos)


def delete_comment(identificador):
    return servicio.eliminar('comments', identificador)
