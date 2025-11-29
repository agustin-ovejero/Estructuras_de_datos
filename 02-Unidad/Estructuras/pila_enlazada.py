
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.prox = None


    def __str__(self):
        return f"{self.dato}"


class PilaEnlazada:
    def __init__(self):
        self.tope = None
        self.cantidad = 0


    def apilar(self, dato):
        mi_nodo = Nodo(dato)

        mi_nodo.prox = self.tope
        self.tope = mi_nodo
        self.cantidad += 1
        return None

    def desapilar(self):
        dato = self.tope.dato
        self.tope = self.tope.prox
        self.cantidad -= 1
        return dato

    def cima(self):
        return self.tope.dato


    def is_empty(self):        
        return self.tope is None

    def __len__(self):
        return self.cantidad

    def __str__(self):
        reco_pila = self.tope
        pila_str = "["
        if self.is_empty():
            pila_str += "]"
            return pila_str
        else:
            if self.cantidad == 1:
                pila_str += str(self.tope.dato) + "]"
                return pila_str
            while reco_pila.prox is not None:
                pila_str += str(reco_pila) + ", "
                reco_pila = reco_pila.prox 
            pila_str += str(reco_pila) + "]"
            return pila_str

a = PilaEnlazada()
a.apilar(3)
a.apilar(8)
a.apilar(9)
a.apilar(1)
a.apilar(3)
print(a)
print(a.cima())
a.desapilar()
print(a)
