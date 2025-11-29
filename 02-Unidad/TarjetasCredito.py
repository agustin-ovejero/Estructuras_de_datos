class TarjetaCredito:
    def __init__(self, titular, numero, banco, limite, balance=0):
        self.titular = titular
        self.numero = numero
        self.banco = banco
        self.limite = limite
        self.balance = balance

    def comprar(self, monto):
        if self.balance + monto > self.limite:
            print("Compra rechazada: supera el límite de crédito.")
        else:
            self.balance += monto
            print(f"Compra aprobada. Nuevo balance: ${self.balance:.2f}")

    def pagar(self, monto):
        if monto > self.balance:
            print("El monto a pagar es mayor que el balance actual.")
        else:
            self.balance -= monto
            print(f"Pago realizado. Nuevo balance: ${self.balance:.2f}")

    def disponible(self):
        return self.limite - self.balance
    
    # Cambiamos el mostrar, por el metodo "magico" __str__
    def __str__(self):
        return f""" Titular: {self.titular}
        Número: {self.numero}
        Banco: {self.banco}
        Límite: ${self.limite}
        Balance actual: ${self.balance}
        Crédito disponible: {self.disponible()} """

# Ejemplo de uso

tarjeta = TarjetaCredito("Ana García", "1234-5678-9012-3456", "Banco Nación", 1000000)
# en vez de llamar el metodo mostrar, basta con solamente hacer el print a la instancia de la tarjeta
print(tarjeta)
tarjeta.comprar(250000)
tarjeta.comprar(80000)
tarjeta.pagar(100000)
#tarjeta.mostrar()
print(tarjeta)
