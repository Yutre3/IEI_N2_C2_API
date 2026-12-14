"""Acciones de consola para users."""
from presentación import presentacion_recursos as interfaz


def obtener_users():
    interfaz.obtener('users')


def obtener_user_por_id():
    interfaz.obtener_uno('users')


def crear_user():
    interfaz.crear('users')


def actualizar_user():
    interfaz.actualizar('users')


def eliminar_user():
    interfaz.eliminar('users')
