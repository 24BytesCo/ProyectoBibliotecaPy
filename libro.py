# Importamos la estructura de datos para la cola
from collections import deque 

class Libro:
    """
    Representa un libro en la biblioteca.
    Ahora incluye una cola para gestionar la lista de espera.
    """
    def __init__(self, id_libro: int | str, titulo: str, autor: str) -> None:
        self.id_libro = id_libro
        self.titulo = titulo
        self.autor = autor
        self.disponible = True
        
        # Cada libro tiene su propia cola de espera.
        self.lista_espera = deque() 

    def __repr__(self) -> str:
        # Mostramos cuántas personas hay en la lista de espera para más claridad.
        estado = "Disponible" if self.disponible else "❌ NO DISPONIBLE"
        return f"Libro(ID: {self.id_libro}, Título: '{self.titulo}', Estado: {estado}, Espera: {len(self.lista_espera)} personas)"