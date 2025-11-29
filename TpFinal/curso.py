class Curso:
    """
    Representa un curso que puede ser tomado por usuarios.
    
    Atributos:
        nombre (str): Nombre del curso
        descripcion (str): Descripcion detallada del contenido del curso
    """
    
    def __init__(self, nombre, descripcion):
        """
        Inicializa un nuevo curso.
        
        Args:
            nombre (str): Nombre del curso
            descripcion (str): Descripcion del curso
        """
        self.nombre = nombre
        self.descripcion = descripcion

    def __str__(self):
        """
        Retorna una representacion en string del curso.
        
        Returns:
            str: Formato "nombre: descripcion"
        """
        return f"{self.nombre}: {self.descripcion}"
