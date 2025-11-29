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
        while i > 0 and self.heap[i].promedio() > self.heap[parent_index].promedio():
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
            if left_child_index < n and self.heap[left_child_index].promedio() > self.heap[max_index].promedio():
                max_index = left_child_index

            # Compara con el hijo derecho
            if right_child_index < n and self.heap[right_child_index].promedio() > self.heap[max_index].promedio():
                max_index = right_child_index

            # Si el nodo actual es el mayor, la propiedad está restaurada
            if max_index == i:
                None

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
        for i in self.heap:
            print(i)

#
def agregar_notas(alum, notas):
    for i in notas:
        alum.agregar_nota(i)

agus = Alumno("Agustin")
notas_agus = [6, 8, 3]
agregar_notas(agus, notas_agus)

mila = Alumno("mila")
notas_mila = [8, 8, 8]
agregar_notas(mila, notas_mila)

dario = Alumno("dario")
notas_dario = [1, 3, 1]
agregar_notas(dario, notas_dario)

fede = Alumno("fede")
notas_fede = [10, 10, 9]
agregar_notas(fede, notas_fede)

maia = Alumno("maia")
notas_maia = [8, 8, 8]
agregar_notas(maia, notas_maia)


lucas = Alumno("Lucas")
notas_lucas = [7, 7, 7]
agregar_notas(lucas, notas_lucas)

nacy = Alumno("Nancy")
notas_nancy = [8, 8, 6]
agregar_notas(nacy, notas_nancy)

chad = Alumno("chad")
notas_chad = [10, 10, 10]
agregar_notas(chad, notas_chad)


alumnos = [agus, mila, dario, fede, maia, lucas, nacy, chad]
max_heap = MaxHeap()

for i in alumnos:
    max_heap.insert(i)

print(max_heap.get_heap_list())
