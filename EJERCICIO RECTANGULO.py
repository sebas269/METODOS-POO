class Rectangulo:
    def __init__(self, largo, ancho):
        self.__largo = largo
        self.__ancho = ancho

    def cambiar_dimensiones(self, largo, ancho):
        if largo > 0 and ancho > 0:
            self.__largo = largo
            self.__ancho = ancho
        else:
            raise ValueError("Las dimensiones deben ser mayores a cero")

    def calcular_area(self):
        return self.__largo * self.__ancho

    def calcular_perimetro(self):
        return 2 * (self.__largo + self.__ancho)

# Prueba de funcionamiento
mi_rectangulo = Rectangulo(10, 5)
print(f"Área: {mi_rectangulo.calcular_area()}")
print(f"Perímetro: {mi_rectangulo.calcular_perimetro()}")