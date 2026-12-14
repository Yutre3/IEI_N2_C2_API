# API JSONPlaceholder: implementación de los seis recursos

Aplicación de consola en Python para gestionar seis recursos de JSONPlaceholder:
GET de colecciones, GET por ID, POST, PUT y DELETE para publicaciones, comentarios,
álbumes, fotos, tareas y usuarios. Incluye consultas de relaciones entre recursos.

**Las escrituras son simuladas:** JSONPlaceholder devuelve una respuesta de éxito,
pero no guarda los cambios. Un ID devuelto por POST no se puede recuperar después
mediante GET. No se requiere cuenta, clave API ni base de datos local.

## Ejecutar

Desde la carpeta `IEI_N2_C2_API`, con Python 3.12:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Si el entorno ya está instalado, basta con `.venv/bin/python main.py`.
Las versiones directas verificadas están fijadas en `requirements.txt`.

## Menús y conexiones

El menú principal ofrece seis grupos de recursos y la opción `0` para salir.
Todos los submenús tienen las siguientes operaciones:

| Opción | Acción | Ruta |
| --- | --- | --- |
| 1 | GET de todos los registros | `/{recurso}` |
| 2 | GET por ID | `/{recurso}/{id}` |
| 3 | POST con datos propios del recurso | `/{recurso}` |
| 4 | PUT completo | `/{recurso}/{id}` |
| 5 | DELETE | `/{recurso}/{id}` |
| 6 | Volver al menú principal | — |

Las listas se presentan en bloques de 20 registros. Enter muestra el siguiente
bloque y `q` vuelve al submenú. La colección se descarga completa; esta paginación
es de presentación. Los usuarios se muestran en fichas verticales con sus campos
anidados. Ctrl+C y fin de entrada cierran limpiamente la aplicación.

Las opciones adicionales consultan las relaciones reales del servicio:

| Origen | Opción | Destino | Ruta |
| --- | --- | --- | --- |
| posts | 7 | Comentarios de una publicación | `/posts/{id}/comments` |
| albums | 7 | Fotos de un álbum | `/albums/{id}/photos` |
| users | 7 | Publicaciones del usuario | `/users/{id}/posts` |
| users | 8 | Álbumes del usuario | `/users/{id}/albums` |
| users | 9 | Tareas del usuario | `/users/{id}/todos` |

## Funcionalidades

- Operaciones CRUD para publicaciones, comentarios, álbumes, fotos, tareas y usuarios.
- Menú persistente con navegación entre recursos y salida explícita.
- Validación de identificadores y campos antes de enviar solicitudes.
- Cliente HTTP compartido con 5 segundos de espera para conexión y 20 para lectura.
- Manejo de errores HTTP, conexión, timeout y respuestas con formato inesperado.
- Consultas de relaciones entre publicaciones, comentarios, álbumes, fotos y usuarios.
- Dependencias directas fijadas y pruebas automatizadas.

El servicio utilizado es [JSONPlaceholder](https://jsonplaceholder.typicode.com/).
La aplicación no requiere MySQL, scripts SQL ni autenticación.

## Datos y validación

| Recurso | IDs existentes | Datos de POST y PUT |
| --- | --- | --- |
| posts | 1–100 | userId, title, body |
| comments | 1–500 | postId, name, email, body |
| albums | 1–100 | userId, title |
| photos | 1–5000 | albumId, title, url, thumbnailUrl |
| todos | 1–200 | userId, title, completed |
| users | 1–10 | name, username, email, address, phone, website, company |

Los rangos corresponden al conjunto fijo de demostración, no a una base de datos
con crecimiento. `userId`, `postId` y `albumId` respetan los rangos del recurso
referenciado. Se validan textos obligatorios, formato básico de correo, URLs HTTP(S)
de fotos y coordenadas finitas en sus rangos. No se comprueba la existencia de un
correo ni se descargan las imágenes. `completed` se envía como booleano JSON,
aceptando sí/no en consola. `address.geo` y `company` se construyen como objetos
anidados; las coordenadas se mantienen como cadenas, según el esquema de JSONPlaceholder.

La actualización utiliza PUT y solicita todos los campos del recurso.
Cualquier respuesta HTTP 2xx se acepta; una escritura exitosa sin cuerpo también es
válida. Las consultas requieren una lista de objetos o un objeto no vacío, según
la operación. No hay reintentos automáticos de escrituras.

## Organización del código

- `auxiliares/recursos.py`: campos, límites, referencias y relaciones.
- `negocio/cliente_api.py`: transporte HTTP y errores `ErrorAPI`.
- `negocio/servicio_recursos.py`: CRUD, validación y consultas relacionadas.
- `negocio/negocio_*.py`: funciones públicas por recurso.
- `presentación/presentacion_recursos.py`: entrada, tablas y paginación.
- `presentación/presentacion_*.py`: acciones de consola por recurso.
- `presentación/menu_api.py`: navegación, acciones y manejo de errores.
- `main.py`: punto de entrada.

La lógica común centraliza el manejo HTTP y la validación. La función
`get_posts(tabla)` permite cargar las publicaciones en una tabla.
Las escrituras devuelven la respuesta y los fallos lanzan `ErrorAPI` o
`ValueError`, que el menú captura. Los módulos de los demás recursos reciben un diccionario para
POST/PUT, por ejemplo `post_todos({'userId': 1, 'title': 'Estudiar', 'completed': False})`.

## Verificación

Pruebas sin red:

```bash
python -m unittest discover -s tests -v
```

Cubren las cinco operaciones de los seis recursos, rutas relacionadas, códigos
2xx/4xx/5xx, errores de conexión y timeout, JSON inválido, respuestas inesperadas,
validaciones antes del envío, entradas incorrectas, navegación, paginación,
booleanos y estructuras anidadas.

Comprobación optativa contra el servicio real (incluye POST/PUT/DELETE simulados):

```bash
python -m tests.comprobar_servicio
```

Comprueba listas, GET por ID, contenido devuelto en creación y actualización,
eliminación y pertenencia de los objetos relacionados. Requiere internet y depende
de la disponibilidad de JSONPlaceholder. No se ejecuta con la suite sin red.
