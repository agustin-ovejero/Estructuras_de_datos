class Fraccion:
    def __init__(self, x, y):
        self.fraccion = [x, y]


    def mult_fraccion(self, x):
        if isinstance(x, Fraccion):
            self.fraccion[0] *= x.fraccion[0]
            self.fraccion[1] *= x.fraccion[1]
            return self.fraccion
        else:
            if isinstance(x, int):
                self.fraccion[0] *= x
                return self.fraccion


    def __add__(self, x):
        if self.fraccion[1] == x.fraccion[1]:
            return Fraccion(self.fraccion[0] + x.fraccion[0], self.fraccion[1])

    def __str__(self):
        return f"{self.fraccion[0]}/{self.fraccion[1]}"