# 📚 Proyecto: Sistema de Gestión de Biblioteca

Este es un prototipo funcional de un sistema para gestionar los libros y usuarios de una biblioteca, desarrollado como parte del curso de Estructura de Datos.

## ✨ Características

El sistema actualmente permite:
-   Registrar nuevos libros y usuarios de forma interactiva.
-   Prestar y devolver libros.
-   **Sistema de lista de espera** para libros no disponibles.
-   Ver el catálogo completo de libros y su disponibilidad.
-   Ver la lista de usuarios registrados.
-   Todo a través de una interfaz de consola.

## 🧠 Estructuras de Datos Utilizadas

Este proyecto implementa las siguientes estructuras de datos lineales para resolver problemas específicos:

-   **Listas (`list`)**: Se utilizan como la estructura principal para almacenar colecciones dinámicas de datos.
    -   **Catálogo de Libros**: Una lista que contiene todos los objetos `Libro` de la biblioteca.
    -   **Registro de Usuarios**: Una lista que contiene todos los objetos `Usuario`.
    -   **Libros Prestados**: Cada objeto `Usuario` tiene su propia lista para gestionar los libros que tiene en su poder.

-   **Colas (`collections.deque`)**: Se utiliza para gestionar las listas de espera de los libros que no están disponibles.
    -   **Lista de Espera**: Cada objeto `Libro` tiene una cola que almacena a los usuarios interesados. Esto garantiza un sistema justo de préstamos bajo el principio **FIFO** (First-In, First-Out), donde el primer usuario en pedir el libro es el primero en recibirlo cuando se devuelve.

## 🚀 Cómo Ejecutar

1.  Asegúrate de tener Python instalado.
2.  Clona o descarga este repositorio.
3.  Abre una terminal en la carpeta del proyecto.
4.  Ejecuta el siguiente comando:
    ```bash
    python main.py
    ```