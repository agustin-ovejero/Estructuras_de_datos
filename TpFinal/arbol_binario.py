# mi arbol
class Nodo:
    """
    Representa un nodo en el arbol binario.
    
    Atributos:
        izq: Referencia al hijo izquierdo (None si no existe)
        der: Referencia al hijo derecho (None si no existe)
        info: Datos almacenados en el nodo
    """
    
    def __init__(self, dato):
        """
        Inicializa un nuevo nodo.
        
        Args:
            dato: Los datos a almacenar en el nodo
        """
        self.izq = None
        self.der = None
        self.info = dato

    def __str__(self):
        """
        Retorna una representacion en string del nodo.
        
        Returns:
            str: Representacion del dato almacenado
        """
        return f"{self.info}"

class ArbolBinario:
    """
    Implementa un arbol binario de busqueda.
    
    Los datos se insertan de forma ordenada comparando el primer elemento
    de cada tupla de datos. Soporta tres tipos de recorridos:
    inorden, preorden y postorden.
    
    Atributos:
        raiz: Nodo raiz del arbol
    """
    
    def __init__(self):
        """Inicializa un arbol binario vacio."""
        self.raiz = None

    def is_empty(self):
        """
        Verifica si el arbol esta vacio.
        
        Returns:
            bool: True si el arbol esta vacio, False en caso contrario
        """
        pass

    def insertar(self, dato):
        """
        Inserta un nuevo dato en el arbol manteniendo el orden.
        
        El dato debe ser una tupla donde el primer elemento es numerico
        (se usa para comparar y mantener orden).
        
        Args:
            dato: Tupla con formato (puntaje, objeto)
            
        Returns:
            None
        """
        self.raiz = self.__insertar_rec(self.raiz, dato)

    def __insertar_rec(self, nodo, dato):
        """
        Funcion recursiva que inserta un dato en el arbol.
        
        Args:
            nodo: Nodo actual en la recursion
            dato: Dato a insertar
            
        Returns:
            Nodo: El nodo insertado o actualizado
        """
        if nodo is None:
            return Nodo(dato)
        
        if dato[0] < nodo.info[0]:
            nodo.izq = self.__insertar_rec(nodo.izq, dato)
        else:
            nodo.der = self.__insertar_rec(nodo.der, dato)
        return nodo

    def inorden(self):
        """
        Recorre el arbol en orden (Izquierda-Raiz-Derecha).
        
        Este recorrido visita el subarbol izquierdo, luego la raiz,
        y finalmente el subarbol derecho. Imprime los datos en orden ascendente.
        
        Returns:
            None (imprime directamente en consola)
        """
        self.__inorden_rec(self.raiz)

    def __inorden_rec(self, nodo):
        """
        Funcion recursiva para recorrido inorden.
        
        Args:
            nodo: Nodo actual en la recursion
            
        Returns:
            None (imprime directamente)
        """
        if nodo is not None:
            self.__inorden_rec(nodo.izq)
            print(nodo.info[0], nodo.info[1])
            self.__inorden_rec(nodo.der)

    def preorden(self):
        """
        Recorre el arbol en preorden (Raiz-Izquierda-Derecha).
        
        Este recorrido visita la raiz primero, luego el subarbol izquierdo,
        y finalmente el subarbol derecho.
        
        Returns:
            None (imprime directamente en consola)
        """
        self.__preorden_rec(self.raiz)

    def __preorden_rec(self, nodo):
        """
        Funcion recursiva para recorrido preorden.
        
        Args:
            nodo: Nodo actual en la recursion
            
        Returns:
            None (imprime directamente)
        """
        if nodo is not None:
            print(nodo.info[0], nodo.info[1])
            self.__preorden_rec(nodo.izq)
            self.__preorden_rec(nodo.der)

    def postorden(self):
        """
        Recorre el arbol en postorden (Izquierda-Derecha-Raiz).
        
        Este recorrido visita el subarbol izquierdo, luego el subarbol derecho,
        y finalmente la raiz.
        
        Returns:
            None (imprime directamente en consola)
        """
        self.__postorden_rec(self.raiz)

    def __postorden_rec(self, nodo):
        """
        Funcion recursiva para recorrido postorden.
        
        Args:
            nodo: Nodo actual en la recursion
            
        Returns:
            None (imprime directamente)
        """
        if nodo is not None:
            self.__postorden_rec(nodo.izq)
            self.__postorden_rec(nodo.der)
            print(nodo.info[0], nodo.info[1])
