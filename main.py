# Contenido de main.py (ACTUALIZADO)

from libro import Libro
from usuario import Usuario
from biblioteca import Biblioteca

def cargar_datos_iniciales(biblioteca):
    """Función para añadir algunos libros y usuarios de ejemplo."""
    biblioteca.registrar_libro(Libro("001", "Cien Años de Soledad", "Gabriel García Márquez"))
    biblioteca.registrar_libro(Libro("002", "El Señor de los Anillos", "J.R.R. Tolkien"))
    biblioteca.registrar_libro(Libro("003", "1984", "George Orwell"))
    
    biblioteca.registrar_usuario(Usuario("U01", "Ana"))
    biblioteca.registrar_usuario(Usuario("U02", "Pedro"))
    
    print("\n Datos iniciales cargados.")

def mostrar_menu():
    """Imprime el menú de opciones actualizado."""
    print("\n--- MENÚ DE LA BIBLIOTECA ---")
    print("1. Prestar libro")
    print("2. Devolver libro")
    print("3. Mostrar catálogo de libros")
    print("4. Mostrar usuarios registrados")
    print("5. Registrar nuevo libro")
    print("6. Registrar nuevo usuario")
    print("7. Salir")
    print("-----------------------------")

# --- Inicio del Programa ---
mi_biblioteca = Biblioteca()
print("Inicializando sistema...")
cargar_datos_iniciales(mi_biblioteca)

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == '1':
        id_libro = input("Ingrese el ID del libro a prestar: ")
        id_usuario = input("Ingrese el ID del usuario: ")
        mi_biblioteca.prestar_libro(id_libro, id_usuario)

    elif opcion == '2':
        id_libro = input("Ingrese el ID del libro a devolver: ")
        id_usuario = input("Ingrese el ID del usuario: ")
        mi_biblioteca.devolver_libro(id_libro, id_usuario)

    elif opcion == '3':
        print("\n--- CATÁLOGO DE LIBROS ---")
        # Obtenemos la lista ordenada del árbol
        catalogo_ordenado = mi_biblioteca.catalogo.recorrido_inorden()
        if not catalogo_ordenado:
            print("El catálogo está vacío.")
        for libro in catalogo_ordenado: # <-- Iteramos sobre la lista del recorrido
            print(libro)

    elif opcion == '4':
        print("\n--- USUARIOS REGISTRADOS ---")
        # Obtenemos la lista ordenada del árbol
        usuarios_ordenados = mi_biblioteca.usuarios.recorrido_inorden()
        if not usuarios_ordenados:
            print("No hay usuarios registrados.")
        for usuario in usuarios_ordenados: # <-- Iteramos sobre la lista del recorrido
            print(usuario)

    elif opcion == '5':
        print("\n--- REGISTRAR NUEVO LIBRO ---")
        id_libro = input("Ingrese el ID para el nuevo libro: ")
        titulo = input("Ingrese el título: ")
        autor = input("Ingrese el autor: ")
        # Validar que el ID no exista (¡esto ahora es rápido!)
        if mi_biblioteca._buscar_libro(id_libro):
            print("❌ Error: Ya existe un libro con ese ID.")
        else:
            nuevo_libro = Libro(id_libro, titulo, autor)
            mi_biblioteca.registrar_libro(nuevo_libro)

    elif opcion == '6':
        print("\n--- REGISTRAR NUEVO USUARIO ---")
        id_usuario = input("Ingrese el ID para el nuevo usuario: ")
        nombre = input("Ingrese el nombre: ")
        # Validar que el ID no exista (¡esto ahora es rápido!)
        if mi_biblioteca._buscar_usuario(id_usuario):
            print("❌ Error: Ya existe un usuario con ese ID.")
        else:
            nuevo_usuario = Usuario(id_usuario, nombre)
            mi_biblioteca.registrar_usuario(nuevo_usuario)

    elif opcion == '7':
        print("¡Gracias por usar el sistema de biblioteca! Adiós.")
        break

    else:
        print("❌ Opción no válida. Por favor, intente de nuevo.")