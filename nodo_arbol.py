class NodoArbol:
    """
    Representa un nodo en un Árbol Binario de Búsqueda.
    Almacena una clave (para ordenar) y los datos completos del objeto.
    """
    def __init__(self, clave, datos):
        self.clave = clave  # El ID (ej: "001", "U01")
        self.datos = datos  # El objeto (ej: Libro(...), Usuario(...))
        self.izquierda = None
        self.derecha = None

    def __repr__(self) -> str:
        # Depuración
        return f"Nodo(Clave: {self.clave}, Datos: {self.datos.nombre if hasattr(self.datos, 'nombre') else self.datos.titulo})"

