class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ColaEnlazada:
    def __init__(self):
        self.frente = None
        self.final = None

    def encolar(self, dato):
        nuevo_nodo = Nodo(dato)
       #if not self.frente:
        if self.esta_vacia() == True:
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            self.final = nuevo_nodo

    def desencolar(self):
        if not self.frente:
            print("La cola está vacía.")
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if not self.frente:
            self.final = None
        return dato

    def esta_vacia(self):
        return self.frente is None

    def ver_frente(self):
        if self.frente:
            return self.frente.dato
        else:
            print("La cola está vacía.")
            return None

    def mostrar(self):
        actual = self.frente
        while actual:
            print(actual.dato)
            actual = actual.siguiente

# Ejemplo de uso

print("Veamos cómo funciona una cola enlazada")
cola = ColaEnlazada()
cola.encolar(40)
cola.encolar(25)
cola.encolar(10)
cola.encolar(30)
print("Elementos en la cola:")
cola.mostrar()
print("Desencolando:", cola.desencolar())
print("Elementos en la cola:")
cola.mostrar()
print("Frente actual:", cola.ver_frente())
cola.encolar(12)
print("Elementos en la cola:")
cola.mostrar()
