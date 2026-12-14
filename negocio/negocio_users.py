"""Operaciones de negocio para users; los datos se reciben como diccionario."""
from negocio import servicio_recursos as servicio


def get_users():
    return servicio.obtener_todos('users')


def get_user_by_id(identificador):
    return servicio.obtener_por_id('users', identificador)


def post_users(datos):
    return servicio.crear('users', datos)


def update_user(identificador, datos):
    return servicio.actualizar('users', identificador, datos)


def delete_user(identificador):
    return servicio.eliminar('users', identificador)
