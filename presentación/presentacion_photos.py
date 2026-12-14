"""Acciones de consola para photos."""
from presentación import presentacion_recursos as interfaz


def obtener_photos():
    interfaz.obtener('photos')


def obtener_photo_por_id():
    interfaz.obtener_uno('photos')


def crear_photo():
    interfaz.crear('photos')


def actualizar_photo():
    interfaz.actualizar('photos')


def eliminar_photo():
    interfaz.eliminar('photos')
