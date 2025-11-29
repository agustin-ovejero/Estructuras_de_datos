class Nodo:
    def __init__(self, dato):
        self.izq = None
        self.dato = dato
        self.der = None



class Arbol:
    def __init__(self):
        self.raiz = None

    def is_empty(self):
        return self.raiz is None


    def insertar(self, dato):
        self.raiz = self.__recu_insertar(self.raiz, dato)


    def __recu_insertar(self, nodo, dato):
        if nodo is None:
            return Nodo(dato)

        if dato < nodo.dato:
            nodo.izq = self.__recu_insertar(nodo.izq, dato)
        else:
            nodo.der = self.__recu_insertar(nodo.der, dato)

        return nodo

    # empiza imprimiendo la raiz del lado izquierdo y luego imprime los nodos de la raiz del lado derecho
    def inorden(self):
        self.__recu_inorden(self.raiz)

    def __recu_inorden(self, nodo):
        if nodo is not None:
            self.__recu_inorden(nodo.izq)
            print(nodo.dato)
            self.__recu_inorden(nodo.der)



a = Arbol()
a.insertar(19)
a.insertar(7)
a.insertar(31)
a.insertar(11)
a.insertar(22)
a.insertar(45)
a.insertar(27)
a.inorden()










