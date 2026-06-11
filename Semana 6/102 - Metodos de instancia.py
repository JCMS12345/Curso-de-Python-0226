class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):

        self.titular = titular
        self.saldo = saldo_inicial
        self.transacciones = []

        print(f"Cuenta creada para: {self.titutal}")

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depositado: Q.{cantidad}")
            print(f"Saldo Actual: {self.saldo}")
        else:
            print("La cantidad debe ser positiva")

    def retirar(self, cantidad):
        if cantidad > 0:
            if self.saldo >= cantidad:
               self.saldo -= cantidad
               print(f"Retirado: Q.{cantidad}")
               print(f"Saldo actual: Q.{self.saldo}")
            else:
                print("La cantidad debe ser positiva")

    def consultar_saldo(self):
        print(f"Titular: {self.titular}")
        print(f"Saldo: {self.saldo}")

cuenta1 =  CuentaBancaria("Ana",1000)

cuenta1.consultar_saldo()
print()
cuenta1.depositar(500)
print()
cuenta1.retirar(100)
print()
cuenta1.retirar(4000)
print()

