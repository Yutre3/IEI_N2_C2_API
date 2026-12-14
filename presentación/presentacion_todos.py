"""Acciones de consola para todos."""
from presentación import presentacion_recursos as interfaz


def obtener_todos():
    interfaz.obtener('todos')


def obtener_todo_por_id():
    interfaz.obtener_uno('todos')


def crear_todo():
    interfaz.crear('todos')


def actualizar_todo():
    interfaz.actualizar('todos')


def eliminar_todo():
    interfaz.eliminar('todos')
