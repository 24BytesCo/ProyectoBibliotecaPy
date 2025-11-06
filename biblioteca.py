# Contenido de biblioteca.py

from libro import Libro
from usuario import Usuario
from arbol_binario_busqueda import ArbolBinarioBusqueda

class Biblioteca:
    """
    Gestiona las colecciones de libros y usuarios de la biblioteca.
    Ahora usa Árboles Binarios de Búsqueda para O(log n) en búsquedas.
    """
    def __init__(self):

        # Cambiamos las listas por Árboles
        self.catalogo = ArbolBinarioBusqueda()
        self.usuarios = ArbolBinarioBusqueda()

    def _buscar_libro(self, id_libro):
        # La lógica de búsqueda ahora se delega al ÁRBOL
        return self.catalogo.buscar(id_libro)

    def _buscar_usuario(self, id_usuario):
        # La lógica de búsqueda ahora se delega al ÁRBOL
        return self.usuarios.buscar(id_usuario)

    def registrar_libro(self, libro: Libro):
        # Usamos el método insertar del ÁRBOL
        self.catalogo.insertar(libro.id_libro, libro)
        print(f" Libro '{libro.titulo}' registrado en el catálogo.")

    def registrar_usuario(self, usuario: Usuario):
        # Usamos el método insertar del ÁRBOL
        self.usuarios.insertar(usuario.id_usuario, usuario)
        print(f" Usuario '{usuario.nombre}' registrado.")

    def prestar_libro(self, id_libro: str, id_usuario: str):
        """Presta un libro o añade al usuario a la lista de espera si no está disponible."""
        
        # Estas funciones AHORA son O(log n)
        libro = self._buscar_libro(id_libro)
        usuario = self._buscar_usuario(id_usuario)

        if not libro:
            print(f"❌ Error: El libro con ID '{id_libro}' no existe.")
            return
        if not usuario:
            print(f"❌ Error: El usuario con ID '{id_usuario}' no existe.")
            return

        # --- La lógica de préstamo no cambia ---
        if libro.disponible:
            libro.disponible = False
            usuario.libros_prestados.append(libro)
            print(f" ¡Préstamo exitoso! '{libro.titulo}' ha sido prestado a {usuario.nombre}.")
        else:
            print(f" El libro '{libro.titulo}' no está disponible.")
            respuesta = input("¿Desea ser añadido a la lista de espera? (s/n): ").lower()
            if respuesta == 's':
                libro.lista_espera.append(usuario)
                print(f" {usuario.nombre} ha sido añadido a la lista de espera de '{libro.titulo}'.")

    def devolver_libro(self, id_libro: str, id_usuario: str):
        """Devuelve un libro y lo asigna al siguiente en la lista de espera si la hay."""
        
        # Estas funciones AHORA son O(log n)
        libro = self._buscar_libro(id_libro)
        usuario = self._buscar_usuario(id_usuario)

        if not libro or not usuario:
            print("❌ Error: Libro o usuario no encontrado.")
            return

        # --- La lógica de devolución no cambia ---
        if libro in usuario.libros_prestados:
            usuario.libros_prestados.remove(libro)
            print(f" ¡Devolución exitosa de '{libro.titulo}' por {usuario.nombre}!")

            if libro.lista_espera:
                siguiente_usuario = libro.lista_espera.popleft() 
                siguiente_usuario.libros_prestados.append(libro)
                print(f" Notificación: El libro ha sido asignado a {siguiente_usuario.nombre}, que era el siguiente en la lista de espera.")
            else:
                libro.disponible = True
        else:
            print(f" Error: El usuario {usuario.nombre} no tiene prestado el libro '{libro.titulo}'.")

    def __repr__(self):
        # Para que funcione, necesitamos contar los nodos.
        # Por simplicidad, usaremos el recorrido inorden.
        num_libros = len(self.catalogo.recorrido_inorden())
        num_usuarios = len(self.usuarios.recorrido_inorden())
        return f"Biblioteca(Libros: {num_libros}, Usuarios: {num_usuarios})"
