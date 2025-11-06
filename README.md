# Proyecto: Sistema de Gestion de Biblioteca

Este es un prototipo funcional de un sistema para gestionar los libros y usuarios de una biblioteca, desarrollado como parte del curso de Estructura de Datos.

## Caracteristicas

- Registrar nuevos libros y usuarios de forma interactiva.
- Validacion de IDs al registrar (evita duplicados).
- Prestar y devolver libros.
- Sistema de lista de espera para libros no disponibles.
- Ver el catalogo completo de libros y su disponibilidad.
- Ver la lista de usuarios registrados.
- Todo a traves de una interfaz de consola.

## Estructuras de Datos Utilizadas

Este proyecto implementa las siguientes estructuras de datos para resolver necesidades especificas:

- Arbol Binario de Busqueda (ABB): Estructura principal para el Catalogo de Libros y el Registro de Usuarios.
  - Claves: `id_libro` para libros y `id_usuario` para usuarios.
  - Beneficio: inserciones y busquedas en O(log n) en promedio.
  - Recorrido inorden para listar elementos ordenados por ID.

- Listas (`list`): Se mantienen para datos locales por entidad.
  - Libros Prestados: Cada `Usuario` conserva una lista con los libros en su poder.

- Colas (`collections.deque`): Gestionan las listas de espera de libros no disponibles.
  - Lista de Espera: FIFO. El primero en solicitar es el primero en recibir tras una devolucion.

## Cambios recientes y motivos

- Se añade clase `NodoArbol` para representar nodos de un ABB.
  - Por que: encapsula clave y datos, y simplifica enlaces izquierda/derecha.

- Se implementa `ArbolBinarioBusqueda` con `insertar`, `buscar` y `recorrido_inorden`.
  - Por que: habilita operaciones eficientes y listados ordenados por clave.

- Se reemplazan listas por ABB en `Biblioteca` para catalogo y usuarios.
  - Por que: mejora la eficiencia de busqueda/validacion a O(log n) y mantiene escalabilidad con mas registros.

- Se actualiza la carga de datos inicial y la validacion al registrar libros/usuarios.
  - Por que: evita IDs duplicados y deja el sistema listo para usar al iniciar.

## Como Ejecutar

1. Asegurate de tener Python instalado.
2. Clona o descarga este repositorio.
3. Abre una terminal en la carpeta del proyecto.
4. Ejecuta:
   ```bash
   python main.py
   ```

