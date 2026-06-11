class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):

        self.titular = titular
        self.saldo_inicial = saldo_inicial
        self.transacciones = []

        print(f"Cuenta creada para: {self.titutal}")

cuenta1 = CuentaBancaria(titular="Cuenta", saldo_inicial=100)
cuenta2 = CuentaBancaria("calors")

print()
print(f"{cuenta1.titutal}: Q{cuenta1.saldo_inicial}")
print(f"{cuenta2.titutal}: Q{cuenta2.saldo_inicial}")

