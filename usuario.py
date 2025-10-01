class Usuario:
    """
    Representa a un miembro de la biblioteca con su ID, nombre y los libros que tiene en préstamo.
    """
    def __init__(self, id_usuario, nombre):
        # El constructor para crear un nuevo usuario.
        self.id_usuario = id_usuario
        self.nombre = nombre
        
        # Cada usuario tiene su propia lista para guardar los libros prestados.
        self.libros_prestados = []

    def __repr__(self) -> str:
        # Muestra el objeto para depuración.
        return f"Usuario(ID: {self.id_usuario}, Nombre: '{self.nombre}', Libros prestados: {len(self.libros_prestados)})"