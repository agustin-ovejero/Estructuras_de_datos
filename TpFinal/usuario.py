class Usuario:
    """
    Representa un usuario del sistema de Consejo Escolar.
    
    Atributos:
        nombre (str): Nombre del usuario
        apellido (str): Apellido del usuario
        dni (str): Documento Nacional de Identidad
        direccion (str): Direccion del domicilio
        cursos (list): Lista de objetos Curso que el usuario ha tomado
    """
    
    def __init__(self, nombre, apellido, dni, direccion):
        """
        Inicializa un nuevo usuario.
        
        Args:
            nombre (str): Nombre del usuario
            apellido (str): Apellido del usuario
            dni (str): DNI del usuario
            direccion (str): Direccion del usuario
        """
        self.nombre = nombre
        self.apellido = apellido
        self.dni = dni
        self.direccion = direccion
        self.cursos = []

    def agregar_curso(self, cursos):
        """
        Agrega uno o varios cursos al usuario.
        
        Puede recibir un objeto Curso individual o una lista de objetos Curso.
        Los cursos se almacenan en la lista de cursos del usuario.
        
        Args:
            cursos: Un objeto Curso o una lista de objetos Curso
            
        Returns:
            None
        """
        if type(cursos) is list:
            if len(cursos) == 0:
                return None
            elif len(cursos) == 1:
                self.cursos.append(cursos[0])
                return None
            for _ in cursos:
                self.cursos.append(_)
            return None

        self.cursos.append(cursos)

    def total_cursos(self):
        """
        Retorna el total de cursos que el usuario ha tomado.
        
        Returns:
            int: Cantidad de cursos en la lista
        """
        return len(self.cursos)

    def __str__(self):
        """
        Retorna una representacion en string del usuario con todos sus datos.
        
        Returns:
            str: Informacion formateada del usuario
        """
        return f"""Nombre: {self.nombre} | Apellido: {self.apellido} | DNI: {self.dni} | dirección: {self.direccion} | total cursos: {self.total_cursos()}"""
