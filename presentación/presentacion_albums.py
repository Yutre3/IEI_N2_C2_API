"""Acciones de consola para albums."""
from presentación import presentacion_recursos as interfaz


def obtener_albums():
    interfaz.obtener('albums')


def obtener_album_por_id():
    interfaz.obtener_uno('albums')


def crear_album():
    interfaz.crear('albums')


def actualizar_album():
    interfaz.actualizar('albums')


def eliminar_album():
    interfaz.eliminar('albums')
