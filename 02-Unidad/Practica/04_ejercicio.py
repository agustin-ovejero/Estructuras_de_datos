

class Punto:
    def __init__(self, eje_x, eje_y):
        self.x = eje_x
        self.y = eje_y

    def suma(self, p2): 
        return Punto(self.x + p2.x, self.y + p2.y)


    def resta(self, p2):
        return Punto(self.x - p2.x, self.y - p2.y)

    def __str__(self):
        return f"{self.x}/{self.y}"



a = Punto(3, 5)
b = Punto(4, 1)
c = a.suma(b)

print(c)


