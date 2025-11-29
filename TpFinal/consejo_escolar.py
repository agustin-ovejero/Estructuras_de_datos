from lista_mayor_enlazada import LinkList
from maxHeap_usuarios import MaxHeap
from arbol_binario import ArbolBinario
from usuario import Usuario # cambios de ultimo momento, whatsap, no me dejava enviar carpetas
from escuela import Escuela
from grafo import Graph

class ConsejoEscolar:
    """
    Coordinador central del sistema de gestion educativa.
    
    ConsejoEscolar es la clase principal que gestiona todos los componentes
    del sistema: usuarios, escuelas, estructuras de datos y algoritmos.
    
    Mantiene:
    - Lista enlazada de usuarios ordenados por puntaje (descendente)
    - Lista enlazada de escuelas ordenadas por puntaje (descendente)
    - Arboles binarios de usuarios y escuelas para traversals
    - MaxHeap (colas de prioridad) para usuarios y escuelas
    - Grafo dirigido Usuario -> Escuela para pathfinding
    
    Attributes:
        name (str): Nombre del consejo escolar
        usuarios (LinkList): Lista enlazada de usuarios con puntajes
        escuelas (LinkList): Lista enlazada de escuelas con puntajes
        arbolbinario_usua (ArbolBinario): Arbol binario de usuarios
        arbolbinario_escu (ArbolBinario): Arbol binario de escuelas
        prioridad_arbor_usua (MaxHeap): Heap de prioridad para usuarios
        prioridad_arbor_escu (MaxHeap): Heap de prioridad para escuelas
        grafo (Graph): Grafo dirigido para pathfinding
    """
    def __init__(self, nombre, usuarios = None, escuelas = None):
        """
        Inicializa una instancia de ConsejoEscolar.
        
        Args:
            nombre (str): Nombre del consejo escolar
            usuarios (LinkList, optional): Lista enlazada preexistente de usuarios. Default None.
            escuelas (LinkList, optional): Lista enlazada preexistente de escuelas. Default None.
        """
        self.name = nombre

        self.arbolbinario_usua = ArbolBinario()
        self.arbolbinario_escu = ArbolBinario()
        
        self.prioridad_arbor_usua = MaxHeap()
        self.prioridad_arbor_escu = MaxHeap()
        usua = LinkList()
        escu = LinkList()
        if usuarios is None and escuelas is None:
            self.usuarios = usua # no va a llevar una lista de usuarios, sino una lista enlazada ordenada
            self.escuelas = escu # Lo mismo que arriba
        else:
            usua.head = usuarios
            escu.head = escuelas
            self.usuarios = usua
            self.escuelas = escu
        
        # Atributo para el grafo dirigido Usuario -> Escuela
        self.grafo = Graph()


    def dar_escuela_mayor_maxHeap(self):
        """
        Extrae y devuelve la escuela con mayor puntaje del MaxHeap.
        
        Esta operacion modifica el heap removiendo el elemento maximo.
        
        Returns:
            tuple: (puntaje, Escuela) con la escuela de mayor puntaje
        """
        return self.prioridad_arbor_escu.extract_max()

    def escuela_mayor_maxHeap(self):
        """
        Devuelve (sin extraer) la escuela con mayor puntaje del MaxHeap.
        
        Esta operacion NO modifica el heap, solo consulta.
        
        Returns:
            tuple: (puntaje, Escuela) con la escuela de mayor puntaje
        """
        return self.prioridad_arbor_escu.peek_max()

    def mostrar_escuelas_maxHeap(self):
        """
        Muestra la lista interna del MaxHeap de escuelas.
        
        Returns:
            list: Lista con todos los elementos (puntaje, Escuela) del heap
        """
        return self.prioridad_arbor_escu.get_heap_list()

    def agregar_escu_maxHeap(self):
        """
        Agrega todas las escuelas de la lista enlazada al MaxHeap.
        
        Itera a traves de la lista enlazada de escuelas y las inserta
        todas en el MaxHeap para crear una cola de prioridad.
        
        Returns:
            None
        """
        reco_escuelas = self.escuelas.head
        if reco_escuelas is None: # Si la lista de escuelas está vacía
            return None
        while reco_escuelas.prox is not None:
            self.prioridad_arbor_escu.insert(reco_escuelas.dato)
            reco_escuelas = reco_escuelas.prox
        self.prioridad_arbor_escu.insert(reco_escuelas.dato)
        return None

    def dar_usuario_mayor_maxHeap(self):
        """
        Extrae y devuelve el usuario con mayor puntaje del MaxHeap.
        
        Esta operacion modifica el heap removiendo el elemento maximo.
        
        Returns:
            tuple: (puntaje, Usuario) con el usuario de mayor puntaje
        """
        return self.prioridad_arbor_usua.extract_max()

    def usuario_mayor_maxHeap(self):
        """
        Devuelve (sin extraer) el usuario con mayor puntaje del MaxHeap.
        
        Esta operacion NO modifica el heap, solo consulta.
        
        Returns:
            tuple: (puntaje, Usuario) con el usuario de mayor puntaje
        """
        return self.prioridad_arbor_usua.peek_max()

    def mostrar_usuarios_maxHeap(self):
        """
        Muestra la lista interna del MaxHeap de usuarios.
        
        Returns:
            list: Lista con todos los elementos (puntaje, Usuario) del heap
        """
        return self.prioridad_arbor_usua.get_heap_list()

    def agregar_usua_maxHeap(self):
        """
        Agrega todos los usuarios de la lista enlazada al MaxHeap.
        
        Itera a traves de la lista enlazada de usuarios y los inserta
        todos en el MaxHeap para crear una cola de prioridad.
        
        Returns:
            None
        """
        reco_usuarios = self.usuarios.head
        if reco_usuarios is None: # Si la lista de escuelas está vacía
            return None
        while reco_usuarios.prox is not None:
            self.prioridad_arbor_usua.insert(reco_usuarios.dato)
            reco_usuarios = reco_usuarios.prox
        self.prioridad_arbor_usua.insert(reco_usuarios.dato)
        return None


    def agregar_escu_arbol(self):
        """
        Agrega todas las escuelas de la lista enlazada al arbol binario.
        
        Itera a traves de la lista enlazada de escuelas e inserta cada una
        en el arbol binario de busqueda, ordenadas por puntaje.
        
        Returns:
            None
        """
        reco_escuelas = self.escuelas.head
        if reco_escuelas is None: # Si la lista de escuelas está vacía
            return None
        while reco_escuelas.prox is not None:
            self.arbolbinario_escu.insertar(reco_escuelas.dato)
            reco_escuelas = reco_escuelas.prox
        self.arbolbinario_escu.insertar(reco_escuelas.dato)
        return None

    def imprime_arbol_escu(self, elecion):
        """
        Imprime el arbol binario de escuelas con un tipo de traversal.
        
        Args:
            elecion (int): Tipo de traversal
                1 = Inorden (ascendente por puntaje)
                2 = Preorden (raiz primero)
                3 = Postorden (hojas primero)
                
        Returns:
            None
        """
        if elecion == 1:
            self.arbolbinario_escu.inorden()
        if elecion == 2:
            self.arbolbinario_escu.preorden()
        if elecion == 3:
            self.arbolbinario_escu.postorden()

    def agregar_usua_arbol(self):
        """
        Agrega todos los usuarios de la lista enlazada al arbol binario.
        
        Itera a traves de la lista enlazada de usuarios e inserta cada uno
        en el arbol binario de busqueda, ordenados por puntaje.
        
        Returns:
            None
        """
        reco_usuarios = self.usuarios.head
        if reco_usuarios is None: # Si la lista de escuelas está vacía
            return None
        while reco_usuarios.prox is not None:
            self.arbolbinario_usua.insertar(reco_usuarios.dato)
            reco_usuarios = reco_usuarios.prox
        self.arbolbinario_usua.insertar(reco_usuarios.dato)
        return None

    def imprime_arbol_usua(self, elecion):
        """
        Imprime el arbol binario de usuarios con un tipo de traversal.
        
        Args:
            elecion (int): Tipo de traversal
                1 = Inorden (ascendente por puntaje)
                2 = Preorden (raiz primero)
                3 = Postorden (hojas primero)
                
        Returns:
            None
        """
        if elecion == 1:
            self.arbolbinario_usua.inorden()
        if elecion == 2:
            self.arbolbinario_usua.preorden()
        if elecion == 3:
            self.arbolbinario_usua.postorden()

    # ===== Métodos para el Grafo =====
    
    def construir_grafo(self):
        """Construye el grafo dirigido Usuario -> Escuela.
        Los usuarios se conectan a escuelas si su puntaje >= puntaje de la escuela.
        Extrae usuarios y escuelas de las listas enlazadas.
        """
        # extraer usuarios de la lista enlazada
        usuarios_list = []
        nodo_u = self.usuarios.head
        while nodo_u is not None:
            usuarios_list.append(nodo_u.dato[1])  # el objeto Usuario está en índice 1
            nodo_u = nodo_u.prox
        
        # extraer escuelas de la lista enlazada
        escuelas_list = []
        nodo_e = self.escuelas.head
        while nodo_e is not None:
            escuelas_list.append(nodo_e.dato[1])  # el objeto Escuela está en índice 1
            nodo_e = nodo_e.prox
        
        # conectar usuarios a escuelas
        self.grafo.connect_users_to_schools(usuarios_list, escuelas_list)

    def conectar_usuario_escuela(self, usuario, escuela):
        """Conecta directamente un usuario a una escuela en el grafo
        si el puntaje del usuario >= puntaje de la escuela.
        """
        user_score = len(usuario.cursos) * 2
        if user_score >= escuela.puntaje:
            self.grafo.add_vertex(usuario)
            self.grafo.add_vertex(escuela)
            if escuela not in self.grafo.adj[self.grafo._index_of(usuario)]:
                self.grafo.adj[self.grafo._index_of(usuario)].append(escuela)
            return True
        return False

    def mostrar_grafo(self):
        """Imprime la representación del grafo."""
        print(self.grafo)

    def buscar_camino_bfs(self, usuario, escuela):
        """Busca el camino más corto entre usuario y escuela usando BFS.
        Devuelve lista de vértices (Usuario/Escuela) que forman el camino.
        """
        return self.grafo.bfs_shortest_path(usuario, escuela)

    def buscar_camino_dfs(self, usuario, escuela):
        """Busca un camino entre usuario y escuela usando DFS.
        No garantiza ser el más corto.
        Devuelve lista de vértices (Usuario/Escuela) que forman el camino.
        """
        return self.grafo.dfs_path(usuario, escuela)

    def buscar_camino_dijkstra(self, usuario, escuela):
        """Busca el camino de menor costo entre usuario y escuela usando Dijkstra.
        El costo es la diferencia entre el puntaje de la escuela y el del usuario.
        Devuelve lista de vértices (Usuario/Escuela) que forman el camino.
        """
        return self.grafo.dijkstra(usuario, escuela)

    # ===== Fin Métodos Grafo =====

    def agregar_usuarios(self, insusua):
        """
        Agrega un usuario a la lista enlazada del consejo.
        
        Calcula el puntaje del usuario (cantidad de cursos * 2) y
        lo agrega en orden descendente a la lista enlazada.
        
        Args:
            insusua (Usuario): Instancia de Usuario a agregar
            
        Returns:
            None
        """
        puntaje = self.calcular_puntaje(insusua)
        mi_usuario = [insusua]
        mi_usuario.insert(0, puntaje)
        self.usuarios.append(mi_usuario)

    def agregar_escuelas(self, insescuela):
        """
        Agrega una escuela a la lista enlazada del consejo.
        
        Obtiene el puntaje de la escuela y la agrega en orden
        descendente a la lista enlazada.
        
        Args:
            insescuela (Escuela): Instancia de Escuela a agregar
            
        Returns:
            None
        """
        puntaje = self.calcular_puntaje_escuela(insescuela)
        mi_escuela = [insescuela]
        mi_escuela.insert(0, puntaje)
        self.escuelas.append(mi_escuela)

    def mostrar_usuarios(self):
        """
        Muestra todos los usuarios de la lista enlazada.
        
        Imprime la representacion de la lista enlazada con usuarios
        ordenados por puntaje en orden descendente.
        
        Returns:
            None
        """
        print(self.usuarios)

    def mostrar_escuelas(self):
        """
        Muestra todas las escuelas de la lista enlazada.
        
        Imprime la representacion de la lista enlazada con escuelas
        ordenadas por puntaje en orden descendente.
        
        Returns:
            None
        """
        print(self.escuelas)

    def calcular_puntaje(self, x):
        """
        Calcula el puntaje de un usuario basado en sus cursos.
        
        El puntaje es 2 puntos por cada curso asociado al usuario.
        Formula: puntaje = cantidad_cursos * 2
        
        Args:
            x (Usuario): Instancia de Usuario
            
        Returns:
            int: Puntaje total del usuario
        """
        puntaje = 0
        for i in x.cursos:
            puntaje += 2
        return puntaje

    def calcular_puntaje_escuela(self, x):
        """
        Obtiene el puntaje minimo requerido de una escuela.
        
        El puntaje de una escuela es el minimo requerido por un usuario
        para poder asistir a esa escuela.
        
        Args:
            x (Escuela): Instancia de Escuela
            
        Returns:
            int: Puntaje minimo de la escuela
        """
        return x.puntaje

    def buscar_usuario_puntaje(self, x):
        """
        Busca un usuario en la lista enlazada por su puntaje.
        
        Args:
            x (int): Puntaje a buscar
            
        Returns:
            Usuario: Usuario con ese puntaje, o None si no existe
        """
        return self.usuarios.buscar(x)

    def buscar_escuela_puntaje(self, x):
        """
        Busca una escuela en la lista enlazada por su puntaje.
        
        Args:
            x (int): Puntaje a buscar
            
        Returns:
            Escuela: Escuela con ese puntaje, o None si no existe
        """
        return self.escuelas.buscar(x)

    def datos_usuarios(self):
        """
        Devuelve la lista enlazada completa de usuarios.
        
        Returns:
            LinkList: Lista enlazada de usuarios
        """
        return self.usuarios
        
    def datos_escuelas(self):
        """
        Devuelve la lista enlazada completa de escuelas.
        
        Returns:
            LinkList: Lista enlazada de escuelas
        """
        return self.escuelas
