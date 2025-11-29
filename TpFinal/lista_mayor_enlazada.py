
class Nodo:
    """
    Nodo de una lista enlazada.
    
    Representa un elemento en la lista enlazada con su dato
    y referencia al siguiente nodo.
    
    Attributes:
        dato: El contenido del nodo (tupla [puntaje, objeto])
        prox (Nodo): Referencia al siguiente nodo o None si es el ultimo
    """
    def __init__(self, value):
        """
        Inicializa un nodo con un valor.
        
        Args:
            value: El dato que almacena el nodo
            
        Returns:
            None
        """
        self.dato = value
        self.prox = None

    def __str__(self):
        """
        Devuelve la representacion en texto del nodo.
        
        Returns:
            str: Representacion del dato del nodo
        """
        return f"{self.dato}"

class LinkList:
    """
    Lista enlazada ordenada por puntaje en orden descendente.
    
    Mantiene usuarios y escuelas ordenados por puntaje. Soporta
    busqueda, eliminacion e insercion en orden.
    
    Los elementos se almacenan como tuplas: [puntaje, objeto]
    donde puntaje es el primer elemento (indice 0).
    
    Attributes:
        head (Nodo): Primer nodo de la lista o None si esta vacia
        cantidad (int): Cantidad total de elementos en la lista
    """
    def __init__(self):
        """
        Inicializa una lista enlazada vacia.
        
        Args:
            None
            
        Returns:
            None
        """
        self.head = None
        self.cantidad = 0

    def is_empty(self):
        """
        Verifica si la lista esta vacia.
        
        Returns:
            bool: True si la lista esta vacia, False en caso contrario
        """
        return self.head is None

    def append(self, dato):
        """
        Agrega un elemento a la lista manteniendo orden descendente.
        
        El elemento se inserta en la posicion correcta para mantener
        la lista ordenada por puntaje en orden DESCENDENTE (mayor a menor).
        
        Args:
            dato (list): Tupla [puntaje, objeto] a insertar
            
        Returns:
            None
        """
        mi_nodo = Nodo(dato)
        # Insert in descending order by dato[0]
        if self.is_empty():
            self.head = mi_nodo
            self.cantidad = 1
            return None

        # Insert at head if new value is greater than current head
        if dato[0] > self.head.dato[0]:
            mi_nodo.prox = self.head
            self.head = mi_nodo
            self.cantidad += 1
            return None

        # Traverse to find correct insertion point (after 'anterior')
        anterior = self.head
        proximo = anterior.prox
        while proximo is not None and dato[0] <= proximo.dato[0]:
            anterior = proximo
            proximo = anterior.prox

        # Insert after 'anterior'
        mi_nodo.prox = proximo
        anterior.prox = mi_nodo
        self.cantidad += 1
        return None

    def eliminar(self, dato):
        """
        Elimina el primer elemento con puntaje igual al indicado.
        
        Args:
            dato (list): Tupla [puntaje, objeto] con puntaje a eliminar
            
        Returns:
            tuple: El elemento eliminado [puntaje, objeto], o -1 si no existe
        """
        if self.is_empty():
            return -1

        # If head matches
        if dato[0] == self.head.dato[0]:
            removed = self.head.dato
            self.head = self.head.prox
            self.cantidad -= 1
            return removed

        anterior = self.head
        proximo = anterior.prox

        while proximo is not None:
            if proximo.dato[0] == dato[0]:
                removed = proximo.dato
                anterior.prox = proximo.prox
                self.cantidad -= 1
                return removed
            anterior = proximo
            proximo = anterior.prox
        return -1

    def buscar(self, dato):
        """
        Busca un elemento por su puntaje en la lista.
        
        Args:
            dato (int): Puntaje a buscar
            
        Returns:
            tuple: Tupla [puntaje, objeto] encontrada, o None si no existe
        """
        if self.is_empty():
            return None

        # check head
        if dato == self.head.dato[0]:
            return self.head.dato

        reco_list = self.head.prox
        while reco_list is not None:
            if reco_list.dato[0] == dato:
                return reco_list.dato
            reco_list = reco_list.prox
        return None

    def __str__(self):
        """
        Devuelve la representacion en texto de toda la lista.
        
        Imprime cada elemento como: puntaje, objeto
        
        Returns:
            str: Representacion de la lista (siempre retorna salto de linea)
        """
        reco_list = self.head
        while reco_list is not None:
            print(reco_list.dato[0], reco_list.dato[1])
            reco_list = reco_list.prox
        return "\n"

    def __len__(self):
        """
        Devuelve la cantidad de elementos en la lista.
        
        Returns:
            int: Cantidad de nodos en la lista
        """
        return self.cantidad
