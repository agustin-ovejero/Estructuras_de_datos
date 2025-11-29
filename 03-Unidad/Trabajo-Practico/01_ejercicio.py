import datetime

class Producto:
    def __init__(self, codigo, descripcion, cantidad, precio_unitario):
        self.codigo = codigo
        self.descipcion = descripcion
        self.cantidad = cantidad 
        self.precio_unitario = precio_unitario
    
    def precio_total(self):
        if self.cantidad != 1:
            return self.precio_unitario * self.cantidad
        return self.precio_unitario

    def __str__(self):
        return f"""nombre del producto: {self.descipcion}\n codigo: {self.codigo}\n cantidad: {self.cantidad}\n precio unitario {self.precio_unitario}
        Precio total: {self.precio_total()}"""


class Factura:
    def __init__(self, numero):
        self.numero = numero
        self.fecha = datetime.datetime.now()
        self.importe = 0
        self.items = []
        self.cant_items = 0

    def __calcular_importe(self):
        if self.cant_items == 0:
            return 0
        cantidad =  0
        for i in self.items:
            cantidad += i.precio_total
        return cantidad


    def __actualizar_cant(self):
        self.cant_items = len(self.items)

    def agregar_items(self, x):
        if x is not isinstance(x, Producto):
            print("tiene que ingresar un producto")
        self.items.append(x)
        self.__actualizar_cant()
        self.__calcular_importe()
    
    def __str__(self):
        return f"""fecha: {self.fecha}\nnumero de factura: {self.numero}\n importe total a pagar: {self.importe}
        total de items: {self.cant_items}"""


leche = Producto(1, "leche fresca", 2, 145)
queso = Producto(3, "queso cremoso", 4, 4032)
