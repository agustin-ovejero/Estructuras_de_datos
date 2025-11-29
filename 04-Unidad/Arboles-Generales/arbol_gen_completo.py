# TAD: Árbol General (n-ario) - ejemplo con múltiples métodos
class NodoGeneral:
    def __init__(self, dato):
        self.dato = dato
        self.hijos = []

    def agregar_hijo(self, nodo):
        self.hijos.append(nodo)

    def __repr__(self):
        return self.dato


from collections import deque


class ArbolGeneral:
    def __init__(self, raiz=None):
        # raiz: NodoGeneral o None
        self.raiz = raiz

    # ---------- Búsquedas auxiliares ----------
    def _buscar_rec(self, nodo, dato):
        if nodo is None:
            return None
        if nodo.dato == dato:
            return nodo
        for h in nodo.hijos:
            r = self._buscar_rec(h, dato)
            if r:
                return r
        return None

    def _buscar_con_padre(self, nodo, dato, padre=None):
        if nodo is None:
            return (None, None)
        if nodo.dato == dato:
            return (nodo, padre)
        for h in nodo.hijos:
            r, p = self._buscar_con_padre(h, dato, nodo)
            if r:
                return (r, p)
        return (None, None)

    # ---------- Operaciones básicas ----------
    def buscar(self, dato):
        "Devuelve el nodo si existe, o None."
        return self._buscar_rec(self.raiz, dato)

    def agregar(self, dato_padre, dato_nuevo):
        "Agrega dato_nuevo como hijo de dato_padre. Si árbol vacío y dato_padre es None, crea la raíz."
        nuevo = NodoGeneral(dato_nuevo)
        if self.raiz is None:
            if dato_padre is None:
                self.raiz = nuevo
                return True
            else:
                return False
        padre = self.buscar(dato_padre)
        if padre:
            padre.agregar_hijo(nuevo)
            return True
        return False

    def eliminar(self, dato):
        "Elimina el nodo con dato (y todo su subárbol). Devuelve True si se eliminó."
        if self.raiz is None:
            return False
        if self.raiz.dato == dato:
            self.raiz = None
            return True
        nodo, padre = self._buscar_con_padre(self.raiz, dato)
        if nodo and padre:
            padre.hijos = [h for h in padre.hijos if h is not nodo]
            return True
        return False

    # ---------- Conteos y propiedades ----------
    def contar_nodos(self):
        def _contar(n):
            if n is None:
                return 0
            total = 1
            for h in n.hijos:
                total += _contar(h)
            return total

        return _contar(self.raiz)

    def contar_hojas(self):
        def _hojas(n):
            if n is None:
                return 0
            if not n.hijos:
                return 1
            s = 0
            for h in n.hijos:
                s += _hojas(h)
            return s

        return _hojas(self.raiz)

    def altura(self):
        "Altura en número de niveles (0 si vacío). raíz sola -> 1."

        def _alt(n):
            if n is None:
                return 0
            if not n.hijos:
                return 1
            return 1 + max(_alt(h) for h in n.hijos)

        return _alt(self.raiz)

    # ---------- Recorridos ----------
    def preorden(self): # imprimira las raices del arbol
        res = []

        def _pre(n):
            if not n:
                return
            res.append(n.dato)
            for h in n.hijos:
                _pre(h)

        _pre(self.raiz)
        return res

    def postorden(self): # Imprime los hijos de la raiz y sub raizes, y por ultimo la raiz
        res = []

        def _post(n):
            if not n:
                return
            for h in n.hijos:
                _post(h)
            res.append(n.dato)

        _post(self.raiz)
        return res

    def por_niveles(self):
        "Devuelve lista plana con nodos por niveles (BFS)."
        if not self.raiz:
            return []
        res = []
        q = deque([self.raiz])
        while q:
            n = q.popleft()
            res.append(n.dato)
            for h in n.hijos:
                q.append(h)
        return res

    def por_niveles_por_lista(self):
        "Devuelve lista de listas; cada sublista son nodos de un nivel."
        if not self.raiz:
            return []
        res = []
        q = deque([self.raiz])
        while q:
            nivel_len = len(q)
            nivel = []
            for _ in range(nivel_len):
                n = q.popleft()
                nivel.append(n.dato)
                for h in n.hijos:
                    q.append(h)
            res.append(nivel)
        return res

    # ---------- Otras utilidades ----------
    def camino_a(self, dato):
        "Devuelve la lista de datos desde la raíz hasta el nodo (incluyendo ambos), o [] si no existe."
        path = []

        def _cam(n):
            if n is None:
                return False
            path.append(n.dato)
            if n.dato == dato:
                return True
            for h in n.hijos:
                if _cam(h):
                    return True
            path.pop()
            return False

        if _cam(self.raiz):
            return path
        return []

    def listar_hojas(self):
        leaves = []

        def _rec(n):
            if not n:
                return
            if not n.hijos:
                leaves.append(n.dato)
            for h in n.hijos:
                _rec(h)

        _rec(self.raiz)
        return leaves

    def aplicar_funcion(self, fn):
        "Aplica fn(nodo.dato) a cada nodo en preorden y devuelve lista de resultados."
        res = []

        def _ap(n):
            if not n:
                return
            res.append(fn(n.dato))
            for h in n.hijos:
                _ap(h)

        _ap(self.raiz)
        return res


# ---------------- Ejemplo de uso ----------------


raiz = NodoGeneral("A")
ar = ArbolGeneral(raiz)
ar.agregar("A", "B")
ar.agregar("A", "C")
ar.agregar("B", "D")
ar.agregar("B", "E")
ar.agregar("C", "F")
ar.agregar("E", "G")

print("Preorden:", ar.preorden())
# print("Postorden:", ar.postorden())
# print("Por niveles (plano):", ar.por_niveles())
# print("Por niveles (por lista):", ar.por_niveles_por_lista())
# print("Cantidad nodos:", ar.contar_nodos())
# print("Cantidad hojas:", ar.contar_hojas())
print("Altura:", ar.altura())
# print("Hojas:", ar.listar_hojas())
# print("Camino a G:", ar.camino_a("G"))
# print("Buscar C:", ar.buscar("C"))
# print("Aplicar funcion (len):", ar.aplicar_funcion(lambda x: len(str(x))))
# print("Eliminar subárbol en B:", ar.eliminar("B"))
# print("Preorden después de eliminar B:", ar.preorden())
