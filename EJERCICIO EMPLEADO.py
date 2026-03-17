class Empleado:
    # Atributo de Clase (Compartido por todas las instancias)
    __contador_empleados = 0

    def __init__(self, nombre, salario):
        self.__nombre = nombre
        self.__salario = salario
        # Cada vez que se crea un objeto, aumentamos el contador de la clase
        Empleado.__contador_empleados += 1

    # --- MÉTODO DE CLASE ---
    @classmethod
    def cantidad_total_empleados(cls):
        """Devuelve el total de empleados creados hasta el momento."""
        return cls.__contador_empleados

    # Métodos de instancia para consulta
    def obtener_datos(self):
        return f"Empleado: {self.__nombre} | Salario: ${self.__salario}"

# --- PRUEBA DEL SISTEMA ---
emp1 = Empleado("Carlos Pérez", 2500)
emp2 = Empleado("Marta Gómez", 3000)
emp3 = Empleado("Luis Torres", 2800)

# Consultamos a la CLASE, no a un objeto específico
print(f"Total de empleados en nómina: {Empleado.cantidad_total_empleados()}")