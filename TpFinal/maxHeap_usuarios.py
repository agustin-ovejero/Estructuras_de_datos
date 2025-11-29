
class MaxHeap:
    """
    Implementa un Max Heap (cola de prioridad maxima) usando un arreglo.
    
    Es una estructura de datos que mantiene el elemento maximo siempre en la raiz.
    Soporta operaciones de insercion y extraccion en tiempo O(log n).
    
    Los elementos se almacenan como tuplas (puntaje, objeto).
    
    Atributos:
        heap (list): Lista que almacena los elementos del heap
    """
    
    def __init__(self):
        """Inicializa un Max Heap vacio."""
        self.heap = []

    def _get_parent_index(self, i):
        """
        Calcula el indice del nodo padre dado un indice.
        
        Args:
            i (int): Indice del nodo hijo
            
        Returns:
            int: Indice del nodo padre
        """
        return (i - 1) // 2

    def _get_left_child_index(self, i):
        """
        Calcula el indice del hijo izquierdo dado un indice.
        
        Args:
            i (int): Indice del nodo padre
            
        Returns:
            int: Indice del hijo izquierdo
        """
        return 2 * i + 1

    def _get_right_child_index(self, i):
        """
        Calcula el indice del hijo derecho dado un indice.
        
        Args:
            i (int): Indice del nodo padre
            
        Returns:
            int: Indice del hijo derecho
        """
        return 2 * i + 2

    def _swap(self, i, j):
        """
        Intercambia dos elementos en el heap.
        
        Args:
            i (int): Indice del primer elemento
            j (int): Indice del segundo elemento
            
        Returns:
            None
        """
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _heapify_up(self, i):
        """
        Restaura la propiedad de Max Heap hacia arriba (para inserciones).
        
        Compara el nodo con su padre y los intercambia si el nodo es mayor,
        continuando hasta que se cumple la propiedad del heap.
        
        Args:
            i (int): Indice del nodo a mover hacia arriba
            
        Returns:
            None
        """
        parent_index = self._get_parent_index(i)

        while i > 0 and self.heap[i][0] > self.heap[parent_index][0]:
            self._swap(i, parent_index)
            i = parent_index
            parent_index = self._get_parent_index(i)

    def _heapify_down(self, i):
        """
        Restaura la propiedad de Max Heap hacia abajo (para extracciones).
        
        Compara el nodo con sus hijos y lo intercambia con el mayor si es menor,
        continuando hasta que se cumple la propiedad del heap.
        
        Args:
            i (int): Indice del nodo a mover hacia abajo
            
        Returns:
            None
        """
        max_index = i
        n = len(self.heap)
        print(n)

        while True:
            left_child_index = self._get_left_child_index(i)
            right_child_index = self._get_right_child_index(i)

            if left_child_index < n and self.heap[left_child_index][0] > self.heap[max_index][0]:
                max_index = left_child_index

            if right_child_index < n and self.heap[right_child_index][0] > self.heap[max_index][0]:
                max_index = right_child_index

            if max_index == i:
                return None

            self._swap(i, max_index)
            i = max_index

    def insert(self, item):
        """
        Inserta un nuevo elemento en el heap.
        
        Args:
            item: Tupla con formato (puntaje, objeto)
            
        Returns:
            None
        """
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1)

    def extract_max(self):
        """
        Elimina y devuelve el elemento maximo (raiz) del heap.
        
        Returns:
            tuple: El elemento maximo del heap, o None si esta vacio
        """
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        max_item = self.heap[0]

        self.heap[0] = self.heap.pop()

        self._heapify_down(0)

        return max_item

    def peek_max(self):
        """
        Retorna el elemento maximo sin eliminarlo del heap.
        
        Returns:
            tuple: El elemento maximo del heap, o None si esta vacio
        """
        return self.heap[0] if self.heap else None

    def is_empty(self):
        """
        Verifica si el heap esta vacio.
        
        Returns:
            bool: True si el heap esta vacio, False en caso contrario
        """
        return len(self.heap) == 0

    def get_heap_list(self):
        """
        Imprime todos los elementos del heap en formato puntaje-objeto.
        
        Returns:
            None (imprime directamente en consola)
        """
        for i in self.heap:
            print(i[0], i[1])
