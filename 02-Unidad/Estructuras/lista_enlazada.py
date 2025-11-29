
# clase nodo
class Nodo:
    def __init__(self, value):
        self.dato = value
        self.prox = None

    def __str__(self):
        return f"{self.dato}"


class LinkList:
    def __init__(self):
        self.head = None
        self.cantidad = 0

    def is_empty(self):
        return self.head is None


    def append(self, dato):
        mi_nodo = Nodo(dato)

        if self.is_empty():
            self.head = mi_nodo
            self.cantidad += 1
            return None
        else:
            if self.cantidad == 1 and dato < self.head.dato:
                mi_nodo.prox = self.head
                self.head = mi_nodo
                self.cantidad += 1
                return None

            if self.cantidad == 1 and dato > self.head.dato:
                self.head.prox = mi_nodo
                self.cantidad += 1
                return None

            anterior = self.head
            proximo = anterior.prox

            if dato < anterior.dato:
                mi_nodo.prox = anterior
                self.head = mi_nodo
                self.cantidad += 1
                return None


            while dato > proximo.dato:
                if proximo.prox is None:

                    proximo.prox = mi_nodo
                    anterior.prox = proximo
                    self.cantidad += 1
                    return None

                anterior = proximo
                proximo = anterior.prox


            mi_nodo.prox = proximo
            anterior.prox = mi_nodo
            self.cantidad += 1
            return None
        
    def eliminar(self, dato):
        if dato == self.head.dato:
            self.head = self.head.prox
            self.cantidad -= 1
            return dato

        anterior = self.head
        proximo = anterior.prox

        while proximo:
            if proximo.dato == dato:
                anterior.prox = proximo.prox
                self.cantidad -= 1
            anterior = proximo
            proximo = anterior.prox
        return -1

    def buscar(self, dato):
        if dato == self.head.dato:
            return 0
        
        reco_list = self.head.prox
        for i in range(1, self.cantidad):
            if reco_list.dato == dato:
                return i
        return None


    def __str__(self):
        mi_list = "["
        if self.cantidad == 1:
            mi_list += str(self.head) + "]"
            return mi_list

        reco_list = self.head
        while reco_list.prox is not None:
            mi_list += str(reco_list) + ", "
            reco_list = reco_list.prox
        mi_list += str(reco_list) + "]"
        return mi_list

    def __len__(self):
        return self.cantidad

           
a = LinkList()
a.append(256)
a.append(257)
a.append(2)
a.append(1)
a.append(3)
a.append(14)
a.append(1000)
print(len(a))
print(a)
a.eliminar(1000)
a.eliminar(3)
print(a)
