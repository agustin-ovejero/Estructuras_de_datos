import os
from usuario import Usuario
from escuela import Escuela
from curso import Curso
from bacante import Bacante
from consejo_escolar import ConsejoEscolar

def limpiar():
    """
    Limpia la pantalla de la consola.
    Usa comando 'clear' en Linux/Mac y 'cls' en Windows.
    """
    os.system('clear' if os.name == 'posix' else 'cls')

# ============== MENÚ PRINCIPAL ==============

def menu_principal(consejo):
    """
    Menu principal del sistema de Consejo Escolar.
    
    Permite acceder a todas las funcionalidades del sistema:
    - Crear y gestionar usuarios
    - Crear y gestionar escuelas
    - Ver usuarios y escuelas
    - Visualizar arboles binarios
    - Usar colas de prioridad (MaxHeap)
    - Trabajar con grafos
    - Buscar caminos entre usuarios y escuelas
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    opcion = "no"
    while opcion != "0":
        limpiar()
        print("=" * 50)
        print(f"CONSEJO ESCOLAR: {consejo.name}")
        print("=" * 50)
        print("\n1. Crear Usuario")
        print("2. Crear Escuela")
        print("3. Ver Usuarios")
        print("4. Ver Escuelas")
        print("5. Ver Arbol Binario de Usuarios")
        print("6. Ver Arbol Binario de Escuelas")
        print("7. Ver MaxHeap de Usuarios")
        print("8. Ver MaxHeap de Escuelas")
        print("9. Construir Grafo")
        print("10. Ver Grafo")
        print("11. Buscar Camino (BFS)")
        print("12. Buscar Camino (DFS)")
        print("13. Buscar Camino (Dijkstra)")
        print("0. Salir")
        
        opcion = input("\nSeleccione una opcion: ").strip()
        
        if opcion == "1":
            crear_usuario(consejo)
        elif opcion == "2":
            crear_escuela(consejo)
        elif opcion == "3":
            menu_ver_usuarios(consejo)
        elif opcion == "4":
            menu_ver_escuelas(consejo)
        elif opcion == "5":
            mostrar_arbol_usuarios(consejo)
        elif opcion == "6":
            mostrar_arbol_escuelas(consejo)
        elif opcion == "7":
            mostrar_maxheap_usuarios(consejo)
        elif opcion == "8":
            mostrar_maxheap_escuelas(consejo)
        elif opcion == "9":
            construir_grafo(consejo)
        elif opcion == "10":
            mostrar_grafo(consejo)
        elif opcion == "11":
            buscar_camino_bfs(consejo)
        elif opcion == "12":
            buscar_camino_dfs(consejo)
        elif opcion == "13":
            buscar_camino_dijkstra(consejo)
        elif opcion != "0":
            print("Opcion invalida")
            input("Presione Enter...")
    
    print("\nHasta luego!")


def crear_usuario(consejo):
    """
    Permite crear un nuevo usuario interactivamente.
    
    Solicita al usuario que ingrese:
    - Nombre
    - Apellido
    - DNI
    - Direccion
    - Cursos que ha tomado
    
    El usuario se agrega automaticamente al consejo escolar.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    print("CREAR USUARIO")
    print("-" * 50)
    
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    dni = input("DNI: ").strip()
    direccion = input("Direccion: ").strip()
    
    usuario = Usuario(nombre, apellido, dni, direccion)
    
    print("\nAgregar cursos (escriba 'listo' para terminar):")
    agregar_cursos_a_usuario(usuario)
    
    consejo.agregar_usuarios(usuario)
    
    print(f"\nUsuario '{nombre}' creado con {usuario.total_cursos()} cursos")
    input("Presione Enter...")

def agregar_cursos_a_usuario(usuario):
    """
    Permite agregar multiples cursos a un usuario.
    
    El usuario puede agregar cursos uno por uno escribiendo 'listo'
    para terminar el proceso de agregacion.
    
    Args:
        usuario (Usuario): Instancia del usuario al que se agregan cursos
        
    Returns:
        None
    """
    seguir = True
    while seguir:
        nombre_curso = input("Nombre del curso: ").strip()
        if nombre_curso.lower() == 'listo':
            seguir = False
        else:
            descripcion_curso = input("Descripcion: ").strip()
            curso = Curso(nombre_curso, descripcion_curso)
            usuario.agregar_curso(curso)
            print(f"Curso '{nombre_curso}' agregado")

def ver_ultimos_usuarios(consejo):
    """
    Muestra los ultimos usuarios agregados al sistema.
    
    Usa la lista enlazada de usuarios ordenados por puntaje
    en orden descendente. Muestra sus detalles principales.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("USUARIOS")
    print("-" * 50)
    
    if consejo.usuarios.is_empty():
        print("No hay usuarios")
    else:
        nodo = consejo.usuarios.head
        num = 1
        while nodo:
            puntaje, user = nodo.dato
            print(f"\n{num}. {user.nombre} {user.apellido}")
            print(f"   DNI: {user.dni}")
            print(f"   Direccion: {user.direccion}")
            print(f"   Puntaje: {puntaje}")
            print(f"   Cursos: {user.total_cursos()}")
            if user.cursos:
                for curso in user.cursos:
                    print(f"      - {curso}")
            nodo = nodo.prox
            num += 1
    
    input("\nPresione Enter...")

def crear_escuela(consejo):
    """
    Permite crear una nueva escuela interactivamente.
    
    Solicita al usuario que ingrese:
    - Nombre
    - Direccion
    - Puntaje minimo requerido
    - Bacantes disponibles
    
    La escuela se agrega automaticamente al consejo escolar.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("CREAR ESCUELA")
    print("-" * 50)
    
    nombre = input("Nombre: ").strip()
    direccion = input("Direccion: ").strip()
    
    try:
        puntaje = int(input("Puntaje requerido: ").strip())
    except ValueError:
        print("Error: El puntaje debe ser un numero")
        input("Presione Enter...")
        return
    
    escuela = Escuela(nombre, direccion, puntaje)
    
    print("\nAgregar bacantes (escriba 'listo' para terminar):")
    agregar_bacantes_a_escuela(escuela)
    
    consejo.agregar_escuelas(escuela)
    
    print(f"\nEscuela '{nombre}' creada con {escuela.total_bacantes()} bacantes")
    input("Presione Enter...")

def agregar_bacantes_a_escuela(escuela):
    """
    Permite agregar multiples bacantes a una escuela.
    
    El usuario puede agregar bacantes uno por uno escribiendo 'listo'
    para terminar el proceso de agregacion.
    
    Args:
        escuela (Escuela): Instancia de la escuela a la que se agregan bacantes
        
    Returns:
        None
    """
    seguir = True
    while seguir:
        nombre_bacante = input("Nombre de la bacante: ").strip()
        if nombre_bacante.lower() == 'listo':
            seguir = False
        else:
            descripcion_bacante = input("Descripcion: ").strip()
            bacante = Bacante(nombre_bacante, descripcion_bacante)
            escuela.agregar_bacante(bacante)
            print(f"Bacante '{nombre_bacante}' agregada")

def ver_escuelas_sistema(consejo):
    """
    Muestra todas las escuelas del sistema.
    
    Usa la lista enlazada de escuelas ordenadas por puntaje
    en orden descendente. Muestra sus detalles principales.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("ESCUELAS")
    print("-" * 50)
    
    if consejo.escuelas.is_empty():
        print("No hay escuelas")
    else:
        nodo = consejo.escuelas.head
        num = 1
        while nodo:
            puntaje, esc = nodo.dato
            print(f"\n{num}. {esc.nombre}")
            print(f"   Direccion: {esc.direccion}")
            print(f"   Puntaje: {puntaje}")
            print(f"   Bacantes: {esc.total_bacantes()}")
            if esc.bacantes:
                for bacante in esc.bacantes:
                    print(f"      - {bacante}")
            nodo = nodo.prox
            num += 1
    
    input("\nPresione Enter...")

def menu_ver_usuarios(consejo):
    """
    Permite ver detalles de usuarios del sistema.
    
    Muestra opciones para seleccionar un usuario y visualizar sus
    propiedades, cursos asociados y puntaje total calculado.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("USUARIOS")
    print("-" * 50)
    
    if consejo.usuarios.is_empty():
        print("No hay usuarios")
    else:
        nodo = consejo.usuarios.head
        contador = 1
        while nodo:
            puntaje, usuario = nodo.dato
            print(f"\nUsuario {contador}")
            print(f"  {usuario}")
            print(f"  Puntaje: {puntaje}")
            if usuario.cursos:
                print(f"  Cursos:")
                for curso in usuario.cursos:
                    print(f"    - {curso}")
            nodo = nodo.prox
            contador += 1
    
    input("\nPresione Enter...")

def menu_ver_escuelas(consejo):
    """
    Permite ver detalles de escuelas del sistema.
    
    Muestra opciones para seleccionar una escuela y visualizar sus
    propiedades, bacantes asociadas y puntaje minimo requerido.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("ESCUELAS")
    print("-" * 50)
    
    if consejo.escuelas.is_empty():
        print("No hay escuelas")
    else:
        nodo = consejo.escuelas.head
        contador = 1
        while nodo:
            puntaje, escuela = nodo.dato
            print(f"\nEscuela {contador}")
            print(f"  {escuela}")
            if escuela.bacantes:
                print(f"  Bacantes:")
                for bacante in escuela.bacantes:
                    print(f"    - {bacante}")
            nodo = nodo.prox
            contador += 1
    
    input("\nPresione Enter...")

# ============== ÁRBOLES BINARIOS ==============

def mostrar_arbol_usuarios(consejo):
    """
    Muestra el arbol binario de usuarios.
    
    Permite elegir entre tres tipos de recorrido:
    - Inorden (Izquierda-Raiz-Derecha): imprime en orden ascendente
    - Preorden (Raiz-Izquierda-Derecha): raiz primero
    - Postorden (Izquierda-Derecha-Raiz): raiz ultimo
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    print("ARBOL BINARIO DE USUARIOS")
    print("-" * 50)
    
    if consejo.usuarios.is_empty():
        print("No hay usuarios")
        input("Presione Enter...")
        return
    
    consejo.agregar_usua_arbol()
    
    print("\n1. Inorden (Izquierda-Raiz-Derecha)")
    print("2. Preorden (Raiz-Izquierda-Derecha)")
    print("3. Postorden (Izquierda-Derecha-Raiz)")
    
    opcion = input("\nElige recorrido: ").strip()
    print("\nRecorrido:")
    print("-" * 50)
    
    if opcion == "1":
        consejo.imprime_arbol_usua(1)
    elif opcion == "2":
        consejo.imprime_arbol_usua(2)
    elif opcion == "3":
        consejo.imprime_arbol_usua(3)
    
    input("\nPresione Enter...")

def mostrar_arbol_escuelas(consejo):
    """
    Muestra el arbol binario de escuelas.
    
    Permite elegir entre tres tipos de recorrido:
    - Inorden (Izquierda-Raiz-Derecha): imprime en orden ascendente
    - Preorden (Raiz-Izquierda-Derecha): raiz primero
    - Postorden (Izquierda-Derecha-Raiz): raiz ultimo
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("ARBOL BINARIO DE ESCUELAS")
    print("-" * 50)
    
    if consejo.escuelas.is_empty():
        print("No hay escuelas")
        input("Presione Enter...")
        return
    
    consejo.agregar_escu_arbol()
    
    print("\n1. Inorden (Izquierda-Raiz-Derecha)")
    print("2. Preorden (Raiz-Izquierda-Derecha)")
    print("3. Postorden (Izquierda-Derecha-Raiz)")
    
    opcion = input("\nElige recorrido: ").strip()
    print("\nRecorrido:")
    print("-" * 50)
    
    if opcion == "1":
        consejo.imprime_arbol_escu(1)
    elif opcion == "2":
        consejo.imprime_arbol_escu(2)
    elif opcion == "3":
        consejo.imprime_arbol_escu(3)
    
    input("\nPresione Enter...")

def mostrar_maxheap_usuarios(consejo):
    """
    Muestra el MaxHeap (cola de prioridad) de usuarios.
    
    Los usuarios se ordenan por su puntaje de mayor a menor.
    El puntaje se calcula como: cantidad_de_cursos * 2
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    print("MAX HEAP DE USUARIOS")
    print("-" * 50)
    
    if consejo.usuarios.is_empty():
        print("No hay usuarios")
        input("Presione Enter...")
        return
    
    consejo.agregar_usua_maxHeap()
    
    print("\nUsuarios (por prioridad):")
    print("-" * 50)
    consejo.mostrar_usuarios_maxHeap()
    
    input("\nPresione Enter...")

def mostrar_maxheap_escuelas(consejo):
    """
    Muestra el MaxHeap (cola de prioridad) de escuelas.
    
    Las escuelas se ordenan por su puntaje de mayor a menor.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("MAX HEAP DE ESCUELAS")
    print("-" * 50)
    
    if consejo.escuelas.is_empty():
        print("No hay escuelas")
        input("Presione Enter...")
        return
    
    consejo.agregar_escu_maxHeap()
    
    print("\nEscuelas (por prioridad):")
    print("-" * 50)
    consejo.mostrar_escuelas_maxHeap()
    
    input("\nPresione Enter...")

def construir_grafo(consejo):
    """
    Construye el grafo dirigido Usuario -> Escuela.
    
    Conecta automaticamente cada usuario a las escuelas para las que
    cumple el requisito: puntaje_usuario >= puntaje_escuela
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("CONSTRUIR GRAFO")
    print("-" * 50)
    
    if consejo.usuarios.is_empty() or consejo.escuelas.is_empty():
        print("Necesitas al menos 1 usuario y 1 escuela")
        input("Presione Enter...")
        return
    
    consejo.construir_grafo()
    print("Grafo construido")
    print("\nConexiones: Usuario -> Escuela si puntaje_usuario >= puntaje_escuela")
    input("Presione Enter...")

def mostrar_grafo(consejo):
    """
    Muestra la representacion del grafo actual.
    
    Imprime cada vertice (usuario o escuela) y sus conexiones.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("GRAFO")
    print("-" * 50)
    
    if not consejo.grafo.vertices:
        print("Grafo vacio, primero construye el grafo")
        input("Presione Enter...")
        return
    
    print(consejo.grafo)
    input("\nPresione Enter...")

def obtener_usuario_escuela(consejo):
    """
    Permite al usuario seleccionar un usuario y una escuela del sistema.
    
    Muestra listas numeradas de usuarios y escuelas disponibles
    y solicita que se seleccione uno de cada.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        tuple: (usuario, escuela) seleccionados, o (None, None) si hay error
    """
    usuarios_list = []
    nodo = consejo.usuarios.head
    while nodo:
        usuarios_list.append(nodo.dato[1])
        nodo = nodo.prox
    
    escuelas_list = []
    nodo = consejo.escuelas.head
    while nodo:
        escuelas_list.append(nodo.dato[1])
        nodo = nodo.prox
    
    if not usuarios_list or not escuelas_list:
        return None, None
    
    print("\nUsuarios:")
    for i, u in enumerate(usuarios_list, 1):
        print(f"{i}. {u.nombre} {u.apellido} (Puntaje: {len(u.cursos) * 2})")
    
    try:
        idx_u = int(input("Elige usuario: ")) - 1
    except:
        return None, None
    
    print("\nEscuelas:")
    for i, e in enumerate(escuelas_list, 1):
        print(f"{i}. {e.nombre} (Puntaje: {e.puntaje})")
    
    try:
        idx_e = int(input("Elige escuela: ")) - 1
    except:
        return None, None
    
    if 0 <= idx_u < len(usuarios_list) and 0 <= idx_e < len(escuelas_list):
        return usuarios_list[idx_u], escuelas_list[idx_e]
    
    return None, None

def mostrar_camino(camino, user, esc, algoritmo):
    """
    Muestra el resultado de una busqueda de camino.
    
    Si existe camino, muestra cada nodo del camino con su tipo
    (Usuario o Escuela) y puntaje.
    Si no existe camino, muestra los puntajes para explicar por que.
    
    Args:
        camino (list): Lista de vertices que forman el camino
        user (Usuario): Usuario inicial
        esc (Escuela): Escuela objetivo
        algoritmo (str): Nombre del algoritmo usado (BFS, DFS, Dijkstra)
        
    Returns:
        None
    """
    if not camino:
        print(f"\nNo hay camino")
        print(f"Puntaje usuario: {len(user.cursos) * 2}")
        print(f"Puntaje escuela: {esc.puntaje}")
    else:
        print(f"\nCamino encontrado ({algoritmo})")
        print(f"Pasos: {len(camino)}")
        for i, v in enumerate(camino, 1):
            if isinstance(v, Usuario):
                print(f"  {i}. Usuario: {v.nombre} {v.apellido} (Puntaje: {len(v.cursos) * 2})")
            else:
                print(f"  {i}. Escuela: {v.nombre} (Puntaje: {v.puntaje})")

def buscar_camino_bfs(consejo):
    """
    Busca el camino mas corto entre usuario y escuela usando BFS.
    
    BFS (Breadth-First Search) garantiza encontrar el camino con menos aristas.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    print("BUSCAR CAMINO - BFS")
    print("-" * 50)
    
    if not consejo.grafo.vertices:
        print("Primero construye el grafo")
        input("Presione Enter...")
        return
    
    user, esc = obtener_usuario_escuela(consejo)
    if not user or not esc:
        print("Seleccion invalida")
        input("Presione Enter...")
        return
    
    camino = consejo.buscar_camino_bfs(user, esc)
    mostrar_camino(camino, user, esc, "BFS")
    input("\nPresione Enter...")

def buscar_camino_dfs(consejo):
    """
    Busca un camino entre usuario y escuela usando DFS.
    
    DFS (Depth-First Search) no garantiza el camino mas corto,
    pero puede ser mas eficiente en algunos casos.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("BUSCAR CAMINO - DFS")
    print("-" * 50)
    
    if not consejo.grafo.vertices:
        print("Primero construye el grafo")
        input("Presione Enter...")
        return
    
    user, esc = obtener_usuario_escuela(consejo)
    if not user or not esc:
        print("Seleccion invalida")
        input("Presione Enter...")
        return
    
    camino = consejo.buscar_camino_dfs(user, esc)
    mostrar_camino(camino, user, esc, "DFS")
    input("\nPresione Enter...")

def buscar_camino_dijkstra(consejo):
    """
    Busca el camino de menor costo entre usuario y escuela usando Dijkstra.
    
    Dijkstra usa pesos en las aristas para encontrar el camino optimo.
    El peso es la diferencia entre el puntaje de la escuela y del usuario.
    
    Args:
        consejo (ConsejoEscolar): Instancia del consejo escolar
        
    Returns:
        None
    """
    limpiar()
    print("BUSCAR CAMINO - DIJKSTRA")
    print("-" * 50)
    
    if not consejo.grafo.vertices:
        print("Primero construye el grafo")
        input("Presione Enter...")
        return
    
    user, esc = obtener_usuario_escuela(consejo)
    if not user or not esc:
        print("Seleccion invalida")
        input("Presione Enter...")
        return
    
    camino = consejo.buscar_camino_dijkstra(user, esc)
    mostrar_camino(camino, user, esc, "Dijkstra")
    input("\nPresione Enter...")

def cargar_datos_mockeados(consejo):
    usuarios_data = [
        ("Juan", "Perez", "12345678", "Calle 1 123", ["Python", "Java", "JavaScript"]),
        ("Maria", "Garcia", "87654321", "Calle 2 456", ["Python", "C++"]),
        ("Carlos", "Lopez", "11223344", "Calle 3 789", ["Java", "Python", "SQL"]),
        ("Ana", "Martinez", "55667788", "Calle 4 101", ["JavaScript", "React"]),
    ]
    
    for nombre, apellido, dni, direccion, cursos_nombres in usuarios_data:
        usuario = Usuario(nombre, apellido, dni, direccion)
        for curso_nombre in cursos_nombres:
            curso = Curso(curso_nombre, f"Curso de {curso_nombre}")
            usuario.agregar_curso(curso)
        consejo.agregar_usuarios(usuario)
    
    escuelas_data = [
        ("Instituto Tecnico A", "Avenida Principal 100", 4, ["Informatica", "Redes", "Bases de Datos"]),
        ("Colegio B", "Avenida 5 200", 2, ["Programacion"]),
        ("Universidad C", "Boulevard 300", 6, ["Ingenieria", "Sistemas", "Computacion"]),
    ]
    
    for nombre, direccion, puntaje, bacantes_nombres in escuelas_data:
        escuela = Escuela(nombre, direccion, puntaje)
        for bacante_nombre in bacantes_nombres:
            bacante = Bacante(bacante_nombre, f"Vacante en {bacante_nombre}")
            escuela.agregar_bacante(bacante)
        consejo.agregar_escuelas(escuela)

def main():
    limpiar()
    nombre = input("Nombre del Consejo Escolar: ").strip()
    if not nombre:
        nombre = "Consejo Escolar"
    
    consejo = ConsejoEscolar(nombre)
    
    cargar_datos_mockeados(consejo)
    
    menu_principal(consejo)

if __name__ == "__main__":
    main()
