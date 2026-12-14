"""Menús CRUD y navegación de las relaciones de JSONPlaceholder."""
from functools import partial
from auxiliares import grupos
from auxiliares.recursos import RELACIONES
from negocio.cliente_api import ErrorAPI
from presentación import presentacion_recursos as interfaz


def menu_recurso(recurso):
    acciones = {
        '1': ('GET (todos)', partial(interfaz.obtener, recurso)),
        '2': ('GET por ID', partial(interfaz.obtener_uno, recurso)),
        '3': ('POST', partial(interfaz.crear, recurso)),
        '4': ('PUT', partial(interfaz.actualizar, recurso)),
        '5': ('DELETE', partial(interfaz.eliminar, recurso)),
    }
    for numero, destino in enumerate(RELACIONES.get(recurso, ()), start=7):
        acciones[str(numero)] = (f'Consultar {destino} relacionados',
                                 partial(interfaz.relacionados, recurso, destino))
    while True:
        print(f'\n=== Operaciones de {recurso} ===')
        for opcion in sorted((*acciones, '6'), key=int):
            print(f'{opcion}. {acciones[opcion][0] if opcion != "6" else "Volver al menú principal"}')
        seleccion = input('Seleccione una operación: ').strip()
        if seleccion == '6':
            return
        if seleccion not in acciones:
            print('Opción no válida. Intente nuevamente.')
            continue
        try:
            acciones[seleccion][1]()
        except (ErrorAPI, ValueError) as error:
            print(f'No se pudo completar la operación: {error}')


def menu_posts():
    menu_recurso('posts')


def menu_comments():
    menu_recurso('comments')


def menu_albums():
    menu_recurso('albums')


def menu_photos():
    menu_recurso('photos')


def menu_todos():
    menu_recurso('todos')


def menu_users():
    menu_recurso('users')


def menu_principal():
    print('JSONPlaceholder: POST, PUT y DELETE son simulados y no persisten.')
    try:
        while True:
            print('\n=== Menú principal ===')
            for opcion, grupo in grupos.items():
                print(f'{opcion}. {grupo}')
            print('0. Salir')
            seleccion = input('Seleccione el grupo de datos [0-6]: ').strip()
            if seleccion == '0':
                return
            if seleccion in grupos:
                menu_recurso(grupos[seleccion])
            else:
                print('Opción no válida. Intente nuevamente.')
    except (EOFError, KeyboardInterrupt):
        print('\nAplicación finalizada.')
