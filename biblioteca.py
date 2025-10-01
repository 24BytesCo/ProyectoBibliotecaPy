# Contenido de biblioteca.py

from libro import Libro
from usuario import Usuario

class Biblioteca:
    """
    Gestiona las colecciones de libros y usuarios de la biblioteca.
    """
    def __init__(self):
        self.catalogo = []
        self.usuarios = []

    def _buscar_libro(self, id_libro):
        for libro in self.catalogo:
            if libro.id_libro == id_libro:
                return libro
        return None

    def _buscar_usuario(self, id_usuario):
        for usuario in self.usuarios:
            if usuario.id_usuario == id_usuario:
                return usuario
        return None

    def registrar_libro(self, libro: Libro):
        self.catalogo.append(libro)
        print(f"✅ Libro '{libro.titulo}' registrado en el catálogo.")

    def registrar_usuario(self, usuario: Usuario):
        self.usuarios.append(usuario)
        print(f"✅ Usuario '{usuario.nombre}' registrado.")

    def prestar_libro(self, id_libro: str, id_usuario: str):
        """Presta un libro o añade al usuario a la lista de espera si no está disponible."""
        libro = self._buscar_libro(id_libro)
        usuario = self._buscar_usuario(id_usuario)

        if not libro:
            print(f"❌ Error: El libro con ID '{id_libro}' no existe.")
            return
        if not usuario:
            print(f"❌ Error: El usuario con ID '{id_usuario}' no existe.")
            return

        if libro.disponible:
            libro.disponible = False
            usuario.libros_prestados.append(libro)
            print(f"✅ ¡Préstamo exitoso! '{libro.titulo}' ha sido prestado a {usuario.nombre}.")
        else:
            print(f"⚠️ El libro '{libro.titulo}' no está disponible.")
            respuesta = input("¿Desea ser añadido a la lista de espera? (s/n): ").lower()
            if respuesta == 's':
                # Usamos .append() para añadir al final de la cola
                libro.lista_espera.append(usuario)
                print(f"✅ {usuario.nombre} ha sido añadido a la lista de espera de '{libro.titulo}'.")

    def devolver_libro(self, id_libro: str, id_usuario: str):
        """Devuelve un libro y lo asigna al siguiente en la lista de espera si la hay."""
        libro = self._buscar_libro(id_libro)
        usuario = self._buscar_usuario(id_usuario)

        if not libro or not usuario:
            print("❌ Error: Libro o usuario no encontrado.")
            return

        if libro in usuario.libros_prestados:
            usuario.libros_prestados.remove(libro)
            print(f"✅ ¡Devolución exitosa de '{libro.titulo}' por {usuario.nombre}!")

            # ¡Lógica clave! Verificamos si hay alguien esperando en la cola.
            if libro.lista_espera:
                # Sacamos al primer usuario de la cola (FIFO)
                siguiente_usuario = libro.lista_espera.popleft() 
                # El libro sigue no disponible, pero ahora para el siguiente usuario
                siguiente_usuario.libros_prestados.append(libro)
                print(f"🔔 Notificación: El libro ha sido asignado a {siguiente_usuario.nombre}, que era el siguiente en la lista de espera.")
            else:
                # Si no hay nadie esperando, el libro vuelve a estar disponible
                libro.disponible = True
        else:
            print(f"⚠️ Error: El usuario {usuario.nombre} no tiene prestado el libro '{libro.titulo}'.")

    def __repr__(self):
        return f"Biblioteca(Libros: {len(self.catalogo)}, Usuarios: {len(self.usuarios)})"