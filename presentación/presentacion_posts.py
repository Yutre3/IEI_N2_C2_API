"""Acciones de consola para posts."""
from presentación import presentacion_recursos as interfaz


def obtener_posts():
    interfaz.obtener('posts')


def obtener_post_por_id():
    interfaz.obtener_uno('posts')


def crear_post():
    interfaz.crear('posts')


def actualizar_post():
    interfaz.actualizar('posts')


def eliminar_post():
    interfaz.eliminar('posts')
