
# MiniHeap (montículo mínimo)
class MiniHeap:
    def __init__(self, iterable=None):
        self._datos = []
        if iterable:
            self.construir_desde(iterable)

    def __len__(self):
        return len(self._datos)

    def esta_vacio(self):
        return len(self._datos) == 0

    def ver_min(self):
        return self._datos[0] if self._datos else None

    def insertar(self, valor):
        # inserta el dato al final de la list y lo ordena
        self._datos.append(valor)
        self._sift_up(len(self._datos) - 1)

    # ordena nuesto heap de menor a mayor
    def extraer_min(self):
        if not self._datos:
            return None
        minimo = self._datos[0]
        ultimo = self._datos.pop() # elimina el ultimo dato de nuestra lista
        if self._datos:
            self._datos[0] = ultimo
            self._sift_down(0)# manda la posición cero
            # self._sift_up(0)
        return minimo

    def construir_desde(self, iterable):
        # agregamos a nuestra variable de instancia los datos pasados en forma de lista
        self._datos = list(iterable)
        n = len(self._datos)

        # con este for conseguimos nuestra variable iterable i que pase a ser la posición
        for i in range((n // 2) - 1, -1, -1):  # es un for que va al reves
            self._sift_down(i)

    def to_list(self):
        return list(self._datos)  # retorna una lista

    # ----- helpers privados -----
    #
    def _sift_up(self, idx):
        # ordena los datos desde la parte final de la lista
        while idx > 0:
            padre = (idx - 1) // 2
            if self._datos[idx] < self._datos[padre]:
                self._datos[idx], self._datos[padre] = self._datos[padre], self._datos[idx]
                idx = padre
            else:
                break

    def _sift_down(self, idx):
        # n = cantidad de datos de nuestra variable de instancia
        n = len(self._datos)
        while True:
            # idx es la posicíon
            # con estas operaciones, conseguimos la posición izq y der
            izq = 2 * idx + 1  # Posición izq
            der = 2 * idx + 2  # Posición der
            menor = idx

            # puede ser lo primero que comprovamos sea para comprovar que estamos comparando datos que esten en el indice de nuestra lista ?
            # luego comprovamos si el dato del indice izq es menor al derecho
            if izq < n and self._datos[izq] < self._datos[menor]:
                menor = izq  # si es así menor pasa a tener el valor de la posición idx
            if der < n and self._datos[der] < self._datos[menor]:
                menor = der
            if menor != idx:
                # cuando cumple esta condición se hare el cambio de posición de datos da la variable de instancia
                self._datos[idx], self._datos[menor] = (
                    self._datos[menor],
                    self._datos[idx],
                )
                idx = menor
            else:
                break


# ----- Ejemplo de uso -----
h = MiniHeap([5, 3, 8, 1, 2, 9])
print("Heap interno:", h.to_list())
h.insertar(0)
print("Heap interno:", h.to_list())
h.insertar(4)
print("Heap interno:", h.to_list())

# h.insertar(12)
# h.insertar(6)
# print("Después insertar 0:", h.to_list())
print("Extraer mínimos:", [h.extraer_min() for _ in range(len(h))])
# h.insertar(4)
# print("Después insertar 4:", h.to_list())
