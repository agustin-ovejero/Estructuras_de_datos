class NodoGeneral:
    def __init__(self, info):
        self.info = info
        self.hijos = [] # Lista donde se guardan los nodo

    def agregar_hijo(self, nodo):
        self.hijos.append(nodo)

    def __str__(self):
        return f"{self.hijos}"

class ArbolGeneral:
    def __init__(self):
        self.raiz = None

    def arbol_vacio(self, dato):
        return dato is None

    def buscar(self, dato):
        """Nos devuelve el nodo si existe, sino None"""
        return self.__buscar_recu(self.raiz, dato)

    # Nodo seria mi raiz(arbol)
    def __buscar_recu(self, nodo, dato):
        if nodo is None:
            return None # si raiz es vacio retornamos None
        if nodo.info == dato: # si el dato de mi nodo es dato buscado retornamos el nodo
            return nodo
        for i in nodo.hijos: # Si ninguno de las condiciones anteriores no coincidio, comenzamos a reccorrer los hijos y subhijos de mi nodo
            g = self.__buscar_recu(i, dato) # yamamos recursivamente a la función y repetimos el mismo proceso
            if g: # si el dato retornado no es None, encontramos el nodo que estamos buscando y lo retornamos
                return g
        return None # si despues de recorrer todos mis hijos y no encontramos el que estamos buscando, retornamos None

    def __buscar_con_padre(self, nodo, dato, padre = None):
        # Función auxiliar y recursiva para buscar un 'dato' en el árbol
        # y devolver el nodo que lo contiene y su nodo 'padre'.

        # 1. Caso base de la recursión: Si el nodo actual es None (no existe),
        # significa que llegamos al final de una rama sin encontrar el dato.
        if nodo is None:
            return (None, None) # Retorna (Nodo encontrado, Nodo padre) = (None, None)

        # 2. Caso base de éxito: Si la información del nodo actual ('nodo.info')
        # es igual al 'dato' que estamos buscando.
        if nodo.info == dato:
            return (nodo, padre) # Retorna el nodo encontrado y su padre.

        # 3. Recorrer los hijos: Iteramos sobre cada uno de los nodos hijos
        # del nodo actual. Se asume que 'nodo.hijos' es una lista o iterable.
        for i in nodo.hijos:
            # Llamada recursiva: Buscamos el 'dato' en el subárbol del hijo 'i'.
            # El 'nodo' actual se convierte en el 'padre' para la siguiente llamada.
            r, p = self.__buscar_con_padre(i, dato, nodo)

            # Comprobación de resultado: Si la llamada recursiva encontró algo (r no es None).
            if r:
                # Si se encuentra, propagamos el resultado hacia arriba inmediatamente.
                return (r, p)

        # 4. Caso de fallo: Si se han revisado todos los hijos del nodo actual
        # y no se encontró el 'dato' en ninguno de sus subárboles.
        return (None, None) # Retorna (None, None)

    def agregar(self, dato_nuevo, dato_padre = None):
        nuevo_nodo = NodoGeneral(dato_nuevo) # creamos la instancia de mi nuevo nodo
        if self.raiz is None: # comprovamos si la raiz de mi arbol esta vacio
            if dato_padre is None: # comprovamos si el dato de mi parametro (dato_padre) sea por defecto None
                # si es none, agregamos el nodo como mi raiz
                self.raiz = nuevo_nodo
                return True
            else:
                return False
        padre = self.buscar(dato_padre) # si mi raiz no esta vacia, vusco el nodo de mi padre, que es en donde voy a incertar mi nodo
        if padre: # si encontramos el padre, agregamos el nodo como hijo a ese padre
            padre.agregar_hijo(nuevo_nodo)
            return True
        return False

    def eliminar(self, dato):
        if self.arbol_vacio(self.raiz): # conprueva si el arbol esta vacio
            return False
        if self.raiz.info == dato: # comprueva que el dato que estamos buscando sea el del raiz
            self.raiz == None
            return True
        nodo, padre = self.__buscar_con_padre(self.raiz, dato) # busca el nodo y retornara el nodo a eliminar y su padre
        if nodo and padre:
            padre.hijos = [i for i in padre.hijos if i is not nodo]
            return True
        return False


    def __contar(self, n):
        if n is None:
            return 0
        total = 1
        for i in n.hijos:
            total += self.__contar(i)
        return total


    def __hojas_recu(self, n):
        if n is None:
            return 0
        if not n.hijos: # me imagino que cuando lleguemos al punto del nodo que no tenga hijos, negaremos el valor que booleano que es falso de la lista de hijos, esto da a entender que estamos en una hoja
            return 1
        s = 0
        for i in n.hijos:
            s += self.__hojas_recu(i)
        return s


    def total_hojas(self):
        return self.__hojas_recu(self.raiz)


    def __recu_altura(self, n):
        if n is None:
            return 0
        if not n.hijos:
            return 1
        return 1 + max(self.__recu_altura(i) for i in n.hijos)

    def altura(self, n = None): # nos da la altura de un nodo
        if n:
            altu = self.__recu_altura(n)
        else:
            altu = self.__recu_altura(self.raiz)
        return altu




    def post_orden(self):# Imprime los hijos de la raiz y sub raizes, y por ultimo la raiz
        res = []
        def _post(n):
            if not n:
                return None
            for h in n.hijos:
                _post(h)
            res.append(n.info)
        _post(self.raiz)
        return res

    def pre_orden(self): # imprimira las raices del arbol y sub arboles
        resu = []
        def _pre(n):
            if not n:
                return None
            resu.append(n.info)
            for h in n.hijos:
                _pre(h)
        _pre(self.raiz)
        return resu

    def __len__(self):
        return self.__contar(self.raiz)

mi_arbol = ArbolGeneral()
mi_arbol.agregar(8)
mi_arbol.agregar(4, 8)
mi_arbol.agregar(3, 8)
mi_arbol.agregar(14, 4)
#mi_arbol.eliminar(14)
print(len(mi_arbol))
print(mi_arbol.total_hojas())
print(mi_arbol.altura())
print(mi_arbol.pre_orden())
print(mi_arbol.post_orden())
