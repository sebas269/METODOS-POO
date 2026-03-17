class Producto:
    def __init__(self, nombre, precio):
        self.__nombre = nombre  # Atributo privado
        # Validación inicial para asegurar que el objeto nazca con datos lógicos
        self.__precio = precio if precio > 0 else 1.0

    # MÉTODO DE INSTANCIA (Getter): Acceder al nombre
    def get_nombre(self):
        return self.__nombre

    # MÉTODO DE INSTANCIA (Getter): Acceder al precio
    def get_precio(self):
        return self.__precio

    # MÉTODO DE INSTANCIA (Setter): Modificar el precio con validación
    def set_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            # Lanzamos una excepción para proteger la lógica de negocio
            raise ValueError("Error: El precio debe ser un valor positivo.")

    # MÉTODO DE INSTANCIA (Funcional): Aplicar lógica de descuento
    def aplicar_descuento(self, porcentaje):
        if 0 <= porcentaje <= 100:
            descuento = self.__precio * (porcentaje / 100)
            self.__precio -= descuento
            print(f"--- Descuento del {porcentaje}% aplicado a {self.__nombre} ---")
        else:
            raise ValueError("Error: El porcentaje de descuento debe estar entre 0 y 100.")

# --- BLOQUE DE PRUEBA (EJECUCIÓN) ---
if __name__ == "__main__":
    try:
        # 1. Instanciamos la clase (creamos el objeto)
        mi_laptop = Producto("Laptop Gamer", 1500000)

        print(f"Producto: {mi_laptop.get_nombre()}")
        print(f"Precio inicial: ${mi_laptop.get_precio():,.2f}")

        # 2. Aplicamos un descuento del 15%
        mi_laptop.aplicar_descuento(15)
        print(f"Precio con descuento: ${mi_laptop.get_precio():,.2f}")

        # 3. Intentamos asignar un precio inválido para probar la seguridad
        print("\nProbando sistema de seguridad (Precio negativo)...")
        mi_laptop.set_precio(-500)

    except ValueError as e:
        # Capturamos el error definido en el setter o en el método de descuento
        print(f"Bloqueo de seguridad: {e}")