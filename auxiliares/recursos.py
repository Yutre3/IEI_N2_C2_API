"""Esquemas de JSONPlaceholder y relaciones del conjunto de demostración."""
from auxiliares import urls

LIMITES = dict(posts=100, comments=500, albums=100, photos=5000, todos=200, users=10)
CAMPOS = {
    'posts': ('userId', 'title', 'body'),
    'comments': ('postId', 'name', 'email', 'body'),
    'albums': ('userId', 'title'),
    'photos': ('albumId', 'title', 'url', 'thumbnailUrl'),
    'todos': ('userId', 'title', 'completed'),
    'users': ('name', 'username', 'email', 'address.street', 'address.suite',
              'address.city', 'address.zipcode', 'address.geo.lat', 'address.geo.lng',
              'phone', 'website', 'company.name', 'company.catchPhrase', 'company.bs'),
}
REFERENCIAS = {'userId': 'users', 'postId': 'posts', 'albumId': 'albums'}
RELACIONES = {'posts': ('comments',), 'albums': ('photos',),
              'users': ('posts', 'albums', 'todos')}
URLS = {recurso: getattr(urls, f'{recurso}_url') for recurso in CAMPOS}


def valor_anidado(datos, campo):
    for parte in campo.split('.'):
        if not isinstance(datos, dict):
            return None
        datos = datos.get(parte)
    return datos


def asignar_anidado(datos, campo, valor):
    partes = campo.split('.')
    for parte in partes[:-1]:
        datos = datos.setdefault(parte, {})
    datos[partes[-1]] = valor
