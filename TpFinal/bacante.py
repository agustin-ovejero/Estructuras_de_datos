class Bacante:
    """
    Representa una vacante (bacante) disponible en una escuela.
    
    Una bacante es una oportunidad o espacio disponible en un programa
    educativo de una escuela.
    
    Atributos:
        nombre (str): Nombre de la bacante
        descripcion (str): Descripcion detallada de la bacante
    """
    
    def __init__(self, nombre, descripcion):
        """
        Inicializa una nueva bacante.
        
        Args:
            nombre (str): Nombre de la bacante
            descripcion (str): Descripcion de la bacante
        """
        self.nombre = nombre
        self.descripcion = descripcion

    def __str__(self):
        """
        Retorna una representacion en string de la bacante.
        
        Returns:
            str: Formato "nombre: descripcion"
        """
        return f"{self.nombre}: {self.descripcion}"
