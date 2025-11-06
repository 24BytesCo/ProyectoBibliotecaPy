from nodo_arbol import NodoArbol

class ArbolBinarioBusqueda:
    """
    Implementa un Árbol Binario de Búsqueda (BST) para gestionar
    los catálogos de libros y usuarios de forma eficiente (O(log n)).
    """
    def __init__(self):
        self.raiz = None

    # --- MÉTODO PÚBLICO: INSERTAR ---
    def insertar(self, clave, datos):
        """Punto de entrada público para insertar un nuevo nodo."""
        if self.raiz is None:
            self.raiz = NodoArbol(clave, datos)
        else:
            self._insertar_recursivo(self.raiz, clave, datos)

    # --- MÉTODO PRIVADO: INSERTAR RECURSIVO ---
    def _insertar_recursivo(self, nodo, clave, datos):
        """Lógica recursiva para encontrar dónde insertar el nuevo nodo."""
        if clave < nodo.clave:
            if nodo.izquierda is None:
                nodo.izquierda = NodoArbol(clave, datos)
            else:
                self._insertar_recursivo(nodo.izquierda, clave, datos)
        elif clave > nodo.clave:
            if nodo.derecha is None:
                nodo.derecha = NodoArbol(clave, datos)
            else:
                self._insertar_recursivo(nodo.derecha, clave, datos)
        # (Omitimos el caso clave == nodo.clave, asumiendo IDs únicos)

    # --- MÉTODO PÚBLICO: BUSCAR ---
    def buscar(self, clave):
        """Punto de entrada público para buscar un dato por su clave."""
        return self._buscar_recursivo(self.raiz, clave)

    # --- MÉTODO PRIVADO: BUSCAR RECURSIVO ---
    def _buscar_recursivo(self, nodo, clave):
        """Lógica recursiva para encontrar un nodo."""
        if nodo is None:
            # Caso base 1: No se encontró
            return None
        
        if nodo.clave == clave:
            # Caso base 2: Se encontró. Devolvemos los datos (el objeto Libro/Usuario)
            return nodo.datos
        
        if clave < nodo.clave:
            return self._buscar_recursivo(nodo.izquierda, clave)
        else:
            return self._buscar_recursivo(nodo.derecha, clave)

    # --- MÉTODO PÚBLICO: RECORRIDO INORDEN ---
    def recorrido_inorden(self):
        """
        Punto de entrada público. Devuelve una lista de todos los
        datos (libros/usuarios) ordenados por clave.
        """
        resultado = []
        self._inorden_recursivo(self.raiz, resultado)
        return resultado

    # --- MÉTODO PRIVADO: RECORRIDO INORDEN RECURSIVO ---
    def _inorden_recursivo(self, nodo, resultado):
        """Lógica recursiva para el recorrido (Izquierda, Raíz, Derecha)."""
        if nodo:
            self._inorden_recursivo(nodo.izquierda, resultado)
            resultado.append(nodo.datos)  # Agregamos el objeto (Libro/Usuario)
            self._inorden_recursivo(nodo.derecha, resultado)

