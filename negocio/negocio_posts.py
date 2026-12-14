"""Operaciones de publicaciones mediante el servicio compartido."""
from negocio import servicio_recursos as servicio


def get_posts(tabla):
    publicaciones = servicio.obtener_todos('posts')
    tabla.clear_rows()
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
    tabla.max_width = 35
    for post in publicaciones:
        tabla.add_row([post.get(campo) for campo in ('id', 'userId', 'title', 'body')])
    return tabla


def get_post_by_id(post_id):
    return servicio.obtener_por_id('posts', post_id)


def post_posts(userId, title, body):
    return servicio.crear('posts', {'userId': userId, 'title': title, 'body': body})


def update_post(post_id, user_id, title, body):
    return servicio.actualizar('posts', post_id, {'userId': user_id, 'title': title, 'body': body})


def delete_post(post_id):
    return servicio.eliminar('posts', post_id)
