class Estudiante:
    def __init__(self, nombre, edad):
        # Atributos privados (indicados con doble guion bajo en Python)
        self.__nombre = nombre
        self.__edad = edad
        self.__notas = []

    # --- MÉTODOS ACCESORES (Getters) ---
    def obtener_nombre(self):
        return self.__nombre

    def obtener_edad(self):
        return self.__edad

    # --- MÉTODOS DE COMPORTAMIENTO ---
    def agregar_nota(self, nota):
        """Agrega una nota validando el rango de 0 a 100."""
        if 0 <= nota <= 100:
            self.__notas.append(nota)
            print(f"Nota {nota} agregada con éxito a {self.__nombre}.")
        else:
            # Lanzamos un error si la nota es inválida
            raise ValueError("Error: La nota debe estar entre 0 y 100.")

    def calcular_promedio(self):
        """Calcula el promedio aritmético de las notas."""
        if not self.__notas:
            return 0.0
        return sum(self.__notas) / len(self.__notas)

# --- PRUEBA DEL SISTEMA ---
try:
    est = Estudiante("Ana García", 20)
    est.agregar_nota(85)
    est.agregar_nota(92)
    # est.agregar_nota(150) # Esto lanzaría el error
    
    print(f"Estudiante: {est.obtener_nombre()}")
    print(f"Promedio: {est.calcular_promedio()}")
except ValueError as e:
    print(e)