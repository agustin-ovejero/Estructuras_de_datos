# mi arbol
class Nodo:
    def __init__(self, dato):
        self.izq = None
        self.der = None
        self.info = dato

    def __str__(self):
        return f"{self.info}"


class ArbolBinario:
    def __init__(self):
        self.raiz = None
       # self.cantidad = 0

    def is_empty(self):
        pass
        return self.raiz is None

    # darle una buelta de tuerca a este metodo, porque si devuelven None, se pierde mi arbol
    ## Solucionaodo, tiene que devolver el nodo, para que mi arbol se mantenga

    def insertar(self, dato):
        self.raiz = self.__insertar_rec(self.raiz, dato)


    def __insertar_rec(self, nodo, dato):
        #print(self.is_empty())
        if nodo is None:
            return Nodo(dato)
        #print(dato < nodo.info)
        if dato < nodo.info:
            nodo.izq = self.__insertar_rec(nodo.izq, dato)
        else:
            nodo.der = self.__insertar_rec(nodo.der, dato)
        return nodo


    # empiza imprimiendo la raiz del lado izquierdo y luego imprime los nodos de la raiz del lado derecho
    def inorden(self):
        self.__inorden_rec(self.raiz)

    def __inorden_rec(self, nodo):
        if nodo is not None:
            self.__inorden_rec(nodo.izq)
            print(nodo.info)
            self.__inorden_rec(nodo.der)

    # empiza imprimiendo la cabeza de la raiz, y imprime los nodos de la del lado izquierdo, yendo hacia abajo los mismos para le lado derecho
    def preorden(self):
        self.__preorden_rec(self.raiz)

    def __preorden_rec(self, nodo):
        if nodo is not None:
            print(nodo.info)
            self.__preorden_rec(nodo.izq)
            self.__preorden_rec(nodo.der)



    def postorden(self):
        self.__postorden_rec(self.raiz)

    # Vamos imprimiendo los nodos de las raices del lado izquierdo, desde abajo hasta arriba, despues de imprimir estos pasamos a los de la derecha y lo ultimo de imprimir sera la raiz
    def __postorden_rec(self, nodo):
        if nodo is not None:
            self.__postorden_rec(nodo.izq)
            self.__postorden_rec(nodo.der)
            print(nodo.info)


    def __len__(self):
        return self.cantidad

a = ArbolBinario()
a.insertar(5)
a.insertar(15)
a.insertar(2)
a.insertar(4)
a.insertar(9)
a.postorden()
