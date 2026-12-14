"""Acciones de consola para comments."""
from presentación import presentacion_recursos as interfaz


def obtener_comments():
    interfaz.obtener('comments')


def obtener_comment_por_id():
    interfaz.obtener_uno('comments')


def crear_comment():
    interfaz.crear('comments')


def actualizar_comment():
    interfaz.actualizar('comments')


def eliminar_comment():
    interfaz.eliminar('comments')
