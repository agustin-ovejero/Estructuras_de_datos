

class Escuela:
    """
    Representa una escuela o institucion educativa en el sistema.
    
    Atributos:
        nombre (str): Nombre de la escuela
        direccion (str): Ubicacion de la escuela
        puntaje (int): Puntaje minimo requerido para que un usuario pueda acceder
        bacantes (list): Lista de objetos Bacante disponibles en la escuela
    """
    
    def __init__(self, nombre, direccion, puntaje):
        """
        Inicializa una nueva escuela.
        
        Args:
            nombre (str): Nombre de la escuela
            direccion (str): Direccion de la escuela
            puntaje (int): Puntaje minimo requerido para acceso
        """
        self.nombre = nombre
        self.direccion = direccion
        self.puntaje = puntaje
        self.bacantes = []

    def total_bacantes(self):
        """
        Retorna el total de bacantes disponibles en la escuela.
        
        Returns:
            int: Cantidad de bacantes en la lista
        """
        return len(self.bacantes)

    def agregar_bacante(self, bacante):
        """
        Agrega una o varias bacantes a la escuela.
        
        Puede recibir un objeto Bacante individual o una lista de objetos Bacante.
        
        Args:
            bacante: Un objeto Bacante o una lista de objetos Bacante
            
        Returns:
            None
        """
        if type(bacante) is list:
            if len(bacante) == 0:
                return None
            elif len(bacante) == 1:
                self.bacantes.append(bacante[0])
                return None
            for _ in bacante:
                self.bacantes.append(_)
            return None

        self.bacantes.append(bacante)

    def __str__(self):
        """
        Retorna una representacion en string de la escuela con todos sus datos.
        
        Returns:
            str: Informacion formateada de la escuela
        """
        return f"Nombre: {self.nombre} | Dirección: {self.direccion} | Puntaje: {self.puntaje} | Total bacantes: {self.total_bacantes()}"
