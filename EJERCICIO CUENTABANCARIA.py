class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self._titular = titular  # Atributo protegido (un guion) para que la hija lo use
        self._saldo = saldo_inicial

    def consultar_saldo(self):
        return self._saldo

    def depositar(self, monto):
        if monto > 0:
            self._saldo += monto
            print(f"Depósito de ${monto} realizado. Nuevo saldo: ${self._saldo}")

# --- CLASE EXTENDIDA (HERENCIA) ---

class CuentaAhorro(CuentaBancaria):
    def __init__(self, titular, saldo_inicial, interes_anual):
        # Llamamos al constructor de la clase padre (Base)
        super().__init__(titular, saldo_inicial)
        # Atributo privado específico de la clase hija
        self.__interes_anual = interes_anual 

    def aplicar_interes(self):
        """Calcula el interés basado en el saldo actual y lo suma."""
        interes_calculado = self._saldo * (self.__interes_anual / 100)
        self._saldo += interes_calculado
        print(f"Interés del {self.__interes_anual}% aplicado. Nuevo saldo: ${self._saldo:.2f}")

    def consultar_interes(self):
        """Método para consultar el atributo privado de interés."""
        return self.__interes_anual

# --- PRUEBA DEL SISTEMA ---
mi_ahorro = CuentaAhorro("Sebastian", 1000, 5.0) # 5% de interés
print(f"Saldo inicial: ${mi_ahorro.consultar_saldo()}")
mi_ahorro.aplicar_interes()
print(f"Interés actual de la cuenta: {mi_ahorro.consultar_interes()}%")