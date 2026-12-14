"""Prueba optativa con red: python -m tests.comprobar_servicio.

Realiza escrituras simuladas contra el servicio público JSONPlaceholder.
"""
from concurrent.futures import ThreadPoolExecutor
from auxiliares.recursos import CAMPOS, RELACIONES, REFERENCIAS
from negocio import servicio_recursos as servicio
from tests.test_api import datos_ejemplo


def comprobar(recurso):
    todos = servicio.obtener_todos(recurso)
    assert todos, f'{recurso}: listado vacío'
    uno = servicio.obtener_por_id(recurso, 1)
    assert uno['id'] == 1, f'{recurso}: ID incorrecto'
    datos = datos_ejemplo(recurso)
    creado = servicio.crear(recurso, datos)
    assert creado.get('id'), f'{recurso}: POST sin ID'
    for campo, valor in datos.items():
        assert creado[campo] == valor, f'{recurso}: POST no devolvió {campo}'
    actualizado = servicio.actualizar(recurso, 1, datos)
    assert actualizado['id'] == 1, f'{recurso}: PUT con ID incorrecto'
    for campo, valor in datos.items():
        assert actualizado[campo] == valor, f'{recurso}: PUT no devolvió {campo}'
    servicio.eliminar(recurso, 1)
    for destino in RELACIONES.get(recurso, ()):
        relacionados = servicio.obtener_relacionados(recurso, 1, destino)
        clave = next(campo for campo, origen in REFERENCIAS.items() if origen == recurso)
        assert relacionados and all(objeto[clave] == 1 for objeto in relacionados)
    return f'{recurso}: {len(todos)} registros; GET, GET ID, POST, PUT, DELETE y relaciones OK'


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as ejecutor:
        for resultado in ejecutor.map(comprobar, CAMPOS):
            print(resultado, flush=True)
