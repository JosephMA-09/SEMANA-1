class CuentaBancaria:
    def __init__(self, titular, saldo, numero_cuenta):
        # Atributos
        self.titular = titular
        self.saldo = saldo
        self.numero_cuenta = numero_cuenta

    # Métodos
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"Se han depositado ${monto}. Nuevo saldo: ${self.saldo}")
        else:
            print("El monto a depositar debe ser positivo.")

    def retirar(self, monto):
        if monto > 0 and monto <= self.saldo:
            self.saldo -= monto
            print(f"Se han retirado ${monto}. Nuevo saldo: ${self.saldo}")
        else:
            print("Fondos insuficientes o monto inválido.")

# Creación de objetos
cuenta1 = CuentaBancaria("Ana Pérez", 1000, "123-456-789")
cuenta2 = CuentaBancaria("Luis Gómez", 500, "987-654-321")

# Uso de métodos
cuenta1.depositar(200)
cuenta1.retirar(150)

cuenta2.depositar(300)
cuenta2.retirar(1000)  # Ejemplo de intento de retiro mayor al saldo 