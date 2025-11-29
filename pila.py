class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class PilaEnlazada:
    def __init__(self):
        self.tope = None

    def apilar(self, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.tope
        self.tope = nuevo_nodo

    def desapilar(self):
        if not self.tope:
            print("La pila está vacía.")
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        return dato

    def esta_vacia(self):
        return self.tope is None

    def ver_tope(self):
        if self.tope:
            return self.tope.dato
        else:
            print("La pila está vacía.")
            return None

    def mostrar(self):
        actual = self.tope
        while actual:
            print(actual.dato)
            actual = actual.siguiente

# Veamos como se muestra la pila

print ("veamos como funciona una pila")
pila = PilaEnlazada()
pila.apilar(10)
pila.apilar(8)
pila.apilar(30)
print("Elementos en la pila:")
pila.mostrar()
print("Desapilando:", pila.desapilar())
pila.mostrar()
print ()
pila.apilar(15)
pila.mostrar()
print("Tope actual:", pila.ver_tope())
pila.apilar(35)
print("Elementos en la pila:")
pila.mostrar()

