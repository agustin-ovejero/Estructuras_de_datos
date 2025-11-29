"""Grafo dirigido simple (Usuario -> Escuela) usando solo listas.

Los usuarios se conectan automáticamente a escuelas cuyo puntaje 
cumple con su puntaje (Usuario puntaje >= Escuela puntaje).

Implementación usando listas (lista de adyacencia).
"""

from usuario import Usuario
from escuela import Escuela


class Graph:
    """
    Grafo dirigido que modela conexiones Usuario -> Escuela.
    
    Los usuarios se conectan a escuelas si su puntaje cumple el requisito
    minimo de la escuela. Implementado con lista de adyacencia usando listas.
    
    Attributes:
        vertices (list): Lista de todos los vertices (Usuario o Escuela)
        adj (list): Lista de listas con los vecinos para cada vertice
    """
    def __init__(self):
        """
        Inicializa un grafo vacio.
        
        Args:
            None
            
        Returns:
            None
        """
        self.vertices = []  # lista de objetos (Usuario o Escuela)
        self.adj = []       # lista de listas: vecinos por índice

    def _index_of(self, v):
        """
        Devuelve el indice de un vertice en la lista vertices.
        
        Args:
            v (Usuario o Escuela): Vertice a buscar
            
        Returns:
            int: Indice del vertice, o -1 si no existe
        """
        try:
            return self.vertices.index(v)
        except ValueError:
            return -1

    def add_vertex(self, v):
        """
        Agrega un vertice al grafo si no existe.
        
        Si el vertice ya existe, devuelve su indice sin modificar nada.
        Si es nuevo, lo agrega a vertices y crea una lista adyacente vacia.
        
        Args:
            v (Usuario o Escuela): Vertice a agregar
            
        Returns:
            int: Indice del vertice en la lista vertices
        """
        idx = self._index_of(v)
        if idx != -1:
            return idx
        self.vertices.append(v)
        self.adj.append([])
        return len(self.vertices) - 1

    def connect_users_to_schools(self, users, schools):
        """
        Conecta usuarios a escuelas creando aristas dirigidas Usuario -> Escuela.
        
        Un usuario se conecta a una escuela si:
            usuario_puntaje >= escuela_puntaje
            
        Donde usuario_puntaje = cantidad_cursos * 2
        
        Args:
            users (list): Lista de objetos Usuario
            schools (list): Lista de objetos Escuela
            
        Returns:
            None
        """
        for user in users:
            self.add_vertex(user)
        for school in schools:
            self.add_vertex(school)

        # crear aristas dirigidas: usuario -> escuela si cumple puntaje
        for user in users:
            user_puntaje = self._calculate_user_score(user)
            for school in schools:
                if user_puntaje >= school.puntaje:
                    iu = self._index_of(user)
                    isch = self._index_of(school)
                    if school not in self.adj[iu]:
                        self.adj[iu].append(school)

    def _calculate_user_score(self, user):
        """
        Calcula el puntaje de un usuario basado en sus cursos.
        
        Formula: puntaje = cantidad_cursos * 2
        
        Args:
            user (Usuario): Usuario cuyo puntaje se calcula
            
        Returns:
            int: Puntaje del usuario
        """
        return len(user.cursos) * 2

    def neighbors(self, v):
        """
        Devuelve las escuelas conectadas a un usuario.
        
        Args:
            v (Usuario o Escuela): Vertice de origen
            
        Returns:
            list: Lista de escuelas conectadas, o None si v no existe
        """
        i = self._index_of(v)
        if i == -1:
            return None
        return list(self.adj[i])

    def bfs_shortest_path(self, start, goal):
        """
        Busca el camino mas corto entre start y goal usando BFS.
        
        BFS (Breadth-First Search) garantiza encontrar el camino con
        menos aristas (numero minimo de pasos).
        
        Args:
            start (Usuario o Escuela): Vertice inicial
            goal (Usuario o Escuela): Vertice objetivo
            
        Returns:
            list: Lista de vertices que forman el camino, o [] si no existe
        """
        si = self._index_of(start)
        gi = self._index_of(goal)
        if si == -1 or gi == -1:
            return []

        n = len(self.vertices)
        visited = [False] * n
        parent = [-1] * n
        queue = [si]
        visited[si] = True

        found = False
        while queue:
            cur = queue.pop(0)
            if cur == gi:
                found = True
                break
            for nb in self.adj[cur]:
                nb_i = self._index_of(nb)
                if not visited[nb_i]:
                    visited[nb_i] = True
                    parent[nb_i] = cur
                    queue.append(nb_i)

        if not found:
            return []

        # reconstruir camino
        path_idx = []
        i = gi
        while i != -1:
            path_idx.append(i)
            i = parent[i]
        path_idx.reverse()
        return [self.vertices[i] for i in path_idx]

    def dfs_path(self, start, goal):
        """
        Busca un camino entre start y goal usando DFS.
        
        DFS (Depth-First Search) explora en profundidad pero NO garantiza
        encontrar el camino mas corto. Util para explorar todos los caminos.
        
        Args:
            start (Usuario o Escuela): Vertice inicial
            goal (Usuario o Escuela): Vertice objetivo
            
        Returns:
            list: Lista de vertices que forman el camino, o [] si no existe
        """
        si = self._index_of(start)
        gi = self._index_of(goal)
        if si == -1 or gi == -1:
            return []

        n = len(self.vertices)
        visited = [False] * n
        parent = [-1] * n
        stack = [si]
        visited[si] = True

        found = False
        while stack:
            cur = stack.pop()
            if cur == gi:
                found = True
                break
            # recorrer vecinos en orden
            for nb in self.adj[cur]:
                nb_i = self._index_of(nb)
                if not visited[nb_i]:
                    visited[nb_i] = True
                    parent[nb_i] = cur
                    stack.append(nb_i)

        if not found:
            return []

        path_idx = []
        i = gi
        while i != -1:
            path_idx.append(i)
            i = parent[i]
        path_idx.reverse()
        return [self.vertices[i] for i in path_idx]

    def dijkstra(self, start, goal, weight_fn=None):
        """
        Busca el camino de menor costo entre start y goal usando Dijkstra.
        
        Dijkstra encuentra el camino optimo cuando existen pesos en las aristas.
        El peso por defecto es la diferencia entre puntajes de escuela y usuario.
        
        Args:
            start (Usuario o Escuela): Vertice inicial
            goal (Usuario o Escuela): Vertice objetivo
            weight_fn (function, optional): Funcion que calcula peso entre vertices.
                Si es None, usa una heuristica por defecto.
                Firma: weight_fn(u, v) -> int (peso positivo)
            
        Returns:
            list: Lista de vertices que forman el camino de menor costo, o [] si no existe
        """
        si = self._index_of(start)
        gi = self._index_of(goal)
        if si == -1 or gi == -1:
            return []

        n = len(self.vertices)
        dist = [float('inf')] * n
        prev = [-1] * n
        visited = [False] * n

        dist[si] = 0

        def default_weight(u, v):
            # peso por defecto: diferencia entre puntajes (usuario vs escuela)
            if isinstance(u, Usuario) and isinstance(v, Escuela):
                user_score = len(u.cursos) * 2
                return max(1, int(abs(v.puntaje - user_score)))
            return 1

        wf = weight_fn if weight_fn is not None else default_weight

        while True:
            # seleccionar no visitado con menor distancia
            u_idx = -1
            best = float('inf')
            for i in range(n):
                if not visited[i] and dist[i] < best:
                    best = dist[i]
                    u_idx = i
            if u_idx == -1 or best == float('inf'):
                break
            if u_idx == gi:
                break
            visited[u_idx] = True

            # relajar aristas salientes
            u = self.vertices[u_idx]
            for v in self.adj[u_idx]:
                v_idx = self._index_of(v)
                if v_idx == -1 or visited[v_idx]:
                    continue
                w = wf(u, v)
                if dist[u_idx] + w < dist[v_idx]:
                    dist[v_idx] = dist[u_idx] + w
                    prev[v_idx] = u_idx

        if dist[gi] == float('inf'):
            return []

        # reconstruir camino
        path_idx = []
        cur = gi
        while cur != -1:
            path_idx.append(cur)
            cur = prev[cur]
        path_idx.reverse()
        return [self.vertices[i] for i in path_idx]

    def __str__(self):
        """
        Devuelve representacion en texto de la lista de adyacencia del grafo.
        
        Muestra cada usuario con su puntaje y la lista de escuelas conectadas.
        
        Returns:
            str: Representacion del grafo
        """
        lines = []
        for i, v in enumerate(self.vertices):
            if isinstance(v, Usuario):
                score = self._calculate_user_score(v)
                info = f"[Usuario: {v.nombre}, puntaje={score}]"
            else:
                info = f"[Escuela: {v.nombre}, puntaje={v.puntaje}]"
            
            school_names = [s.nombre for s in self.adj[i]]
            lines.append(f"{info} -> {school_names}")
        return "\n".join(lines)




