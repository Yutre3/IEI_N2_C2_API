"""Operaciones de negocio para todos; los datos se reciben como diccionario."""
from negocio import servicio_recursos as servicio


def get_todos():
    return servicio.obtener_todos('todos')


def get_todo_by_id(identificador):
    return servicio.obtener_por_id('todos', identificador)


def post_todos(datos):
    return servicio.crear('todos', datos)


def update_todo(identificador, datos):
    return servicio.actualizar('todos', identificador, datos)


def delete_todo(identificador):
    return servicio.eliminar('todos', identificador)
