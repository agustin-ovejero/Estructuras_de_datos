class Alumno:
    def __init__(self, nombre):
        self.name = nombre
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def promedio(self):
        return sum(self.notas) // len(self.notas)

    def __str__(self):
        return f"estudiante {self.name}, promedio de {self.promedio()}"






class MaxHeap:
    def __init__(self):
        """Inicializa un Max Heap vacío."""
        self.heap = [] # Acá es en donde guardamos todos nuestros nodos

    def _get_parent_index(self, i):
        """Devuelve el índice del padre."""
        return (i - 1) // 2

    def _get_left_child_index(self, i):
        """Devuelve el índice del hijo izquierdo."""
        return 2 * i + 1

    def _get_right_child_index(self, i):
        """Devuelve el índice del hijo derecho."""
        return 2 * i + 2

    def _swap(self, i, j):
        """Intercambia los elementos en los índices i y j."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _heapify_up(self, i):
        """
        Asegura la propiedad de Max Heap hacia arriba (para inserciones).
        Compara el nodo con su padre y los intercambia si el nodo es mayor.
        """
        parent_index = self._get_parent_index(i) # consigue el indice del padre

        # Sigue subiendo mientras no sea la raíz y el nodo sea mayor que su padre
        while i > 0 and self.heap[i] > self.heap[parent_index]:
            self._swap(i, parent_index)
            i = parent_index
            parent_index = self._get_parent_index(i)

    def _heapify_down(self, i):
        """
        Asegura la propiedad de Max Heap hacia abajo (para extracciones).
        Compara el nodo con sus hijos y lo intercambia con el mayor si es menor.
        """
        max_index = i
        n = len(self.heap)

        while True:
            left_child_index = self._get_left_child_index(i)
            right_child_index = self._get_right_child_index(i)

            # Compara con el hijo izquierdo
            if left_child_index < n and self.heap[left_child_index] > self.heap[max_index]:
                max_index = left_child_index

            # Compara con el hijo derecho
            if right_child_index < n and self.heap[right_child_index] > self.heap[max_index]:
                max_index = right_child_index

            # Si el nodo actual es el mayor, la propiedad está restaurada
            if max_index == i:
                break

            # Si no, intercambia con el hijo mayor y continúa bajando
            self._swap(i, max_index)
            i = max_index


    def insert(self, item):
        """Inserta un nuevo elemento en el heap."""
        self.heap.append(item)
        self._heapify_up(len(self.heap) - 1) # Restaura la propiedad del heap

    def extract_max(self):
        """Elimina y devuelve el elemento más grande (la raíz)."""
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        # El máximo es la raíz
        max_item = self.heap[0]

        # Mueve el último elemento a la raíz
        self.heap[0] = self.heap.pop()

        # Restaura la propiedad del heap desde la raíz
        self._heapify_down(0)

        return max_item

    def peek_max(self):
        """Devuelve el elemento más grande sin eliminarlo."""
        return self.heap[0] if self.heap else None

    def is_empty(self):
        """Verifica si el heap está vacío."""
        return len(self.heap) == 0

    def get_heap_list(self):
        """Devuelve la lista interna que representa el heap (solo para visualización)."""
        return self.heap

# --- Uso de la clase ---
agus = Alumno("Agustin")
notas_agus = [6, 8, 3]
for i in notas_agus:
    agus.agregar_nota(i)

mila = Alumno("milanga")
notas_mila = [8, 8, 8]
for i in notas_mila:
    mila.agregar_nota(i)

# print("--- Creando e Insertando elementos ---")
# max_heap = MaxHeap()
# elementos = [50, 30, 70, 10, 80, 20, 60]

# for el in elementos:
#     max_heap.insert(el)
#     print(f"Insertado {el}. Heap actual: {max_heap.get_heap_list()}")

# print("\n--- Extrayendo el Máximo ---")
# #
# while not max_heap.is_empty():
#     max_val = max_heap.extract_max()
#     print(f"Máximo extraído: {max_val}. Heap restante: {max_heap.get_heap_list()}")
