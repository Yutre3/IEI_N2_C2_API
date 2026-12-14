"""Entrada validada y salida paginada según el esquema de cada recurso."""
from prettytable import PrettyTable
from auxiliares.recursos import CAMPOS, LIMITES, REFERENCIAS, asignar_anidado, valor_anidado
from negocio import servicio_recursos as servicio

TAMANO_PAGINA = 20


def solicitar_id(recurso):
    while True:
        try:
            valor = int(input(f'ID de {recurso} [1-{LIMITES[recurso]}]: '))
            return servicio.validar_id(recurso, valor)
        except ValueError as error:
            print(f'Entrada inválida: {error}')


def solicitar_datos(recurso):
    datos = {}
    for campo in CAMPOS[recurso]:
        while True:
            try:
                if campo in REFERENCIAS:
                    print(f'{campo}:')
                    valor = solicitar_id(REFERENCIAS[campo])
                elif campo == 'completed':
                    entrada = input('¿Completada? [sí/no]: ').strip().lower()
                    if entrada not in ('sí', 'si', 's', 'no', 'n'):
                        raise ValueError('Responda sí o no.')
                    valor = entrada in ('sí', 'si', 's')
                else:
                    valor = input(f'{campo}: ').strip()
                servicio.validar_campo(campo, valor)
                asignar_anidado(datos, campo, valor)
                break
            except ValueError as error:
                print(error)
    return datos


def llenar_tabla(recurso, objetos, tabla=None):
    if tabla is None:
        tabla = PrettyTable()
    tabla.clear_rows()
    campos = ('id',) + CAMPOS[recurso]
    tabla.field_names = list(campos)
    tabla.max_width = 35
    for objeto in objetos:
        tabla.add_row([valor_anidado(objeto, campo) for campo in campos])
    return tabla


def mostrar(recurso, objetos):
    if not objetos:
        print('No se encontraron registros.')
        return
    # Los usuarios tienen muchos campos anidados: una ficha vertical evita tablas enormes.
    for inicio in range(0, len(objetos), TAMANO_PAGINA):
        pagina = objetos[inicio:inicio + TAMANO_PAGINA]
        if recurso == 'users':
            for objeto in pagina:
                tabla = PrettyTable(['Campo', 'Valor'])
                tabla.max_width = 65
                tabla.align = 'l'
                for campo in ('id',) + CAMPOS[recurso]:
                    tabla.add_row([campo, valor_anidado(objeto, campo)])
                print(tabla)
        else:
            print(llenar_tabla(recurso, pagina))
        print(f'Registros {inicio + 1}-{inicio + len(pagina)} de {len(objetos)}.')
        if inicio + TAMANO_PAGINA < len(objetos):
            if input('Enter para continuar; q para volver: ').strip().lower() == 'q':
                return


def obtener(recurso):
    mostrar(recurso, servicio.obtener_todos(recurso))


def obtener_uno(recurso):
    mostrar(recurso, [servicio.obtener_por_id(recurso, solicitar_id(recurso))])


def crear(recurso):
    resultado = servicio.crear(recurso, solicitar_datos(recurso))
    print('Creación simulada exitosa; los cambios no se guardan en el servidor.')
    if resultado:
        mostrar(recurso, [resultado])


def actualizar(recurso):
    identificador = solicitar_id(recurso)
    resultado = servicio.actualizar(recurso, identificador, solicitar_datos(recurso))
    print('Actualización simulada exitosa; los cambios no se guardan en el servidor.')
    if resultado:
        mostrar(recurso, [resultado])


def eliminar(recurso):
    servicio.eliminar(recurso, solicitar_id(recurso))
    print('Eliminación simulada exitosa; los cambios no se guardan en el servidor.')


def relacionados(recurso, destino):
    mostrar(destino, servicio.obtener_relacionados(recurso, solicitar_id(recurso), destino))
