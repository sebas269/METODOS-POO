class TarjetaCredito:
    def __init__(self, numero):
        self.__numero = str(numero).replace(" ", "") # Limpiamos espacios

    @staticmethod
    def validar_luhn(numero):
        """
        Aplica el algoritmo de Luhn para validar un número de tarjeta.
        1. Invierte el número.
        2. Multiplica por 2 los dígitos en posiciones pares.
        3. Si el resultado es > 9, resta 9.
        4. Suma todos los dígitos. Si el total es múltiplo de 10, es válido.
        """
        digitos = [int(d) for d in str(numero).replace(" ", "")]
        check_digit = digitos.pop()  # El último dígito es el de control
        digitos.reverse()
        
        sumatoria = 0
        for i, d in enumerate(digitos):
            if i % 2 == 0:  # Posiciones pares (empezando desde el revés)
                d *= 2
                if d > 9: d -= 9
            sumatoria += d
        
        return (sumatoria + check_digit) % 10 == 0

    def es_valida(self):
        """Usa el método estático para validar la propia instancia."""
        return TarjetaCredito.validar_luhn(self.__numero)

# --- PRUEBA DEL SISTEMA ---
# Un número válido de prueba (puedes buscar números de prueba de Visa/Mastercard)
num_prueba = "49927398716" 

# Uso directo como utilidad (sin crear objeto)
print(f"¿Es válido el número {num_prueba}?: {TarjetaCredito.validar_luhn(num_prueba)}")

# Uso como objeto
mi_tarjeta = TarjetaCredito(num_prueba)
if mi_tarjeta.es_valida():
    print("La tarjeta ha sido procesada correctamente.")
else:
    print("Error: Tarjeta inválida.")