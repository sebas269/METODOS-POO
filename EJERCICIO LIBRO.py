class Libro:
    def __init__(self, titulo, autor, total_paginas):
        # Atributos privados
        self.__titulo = titulo
        self.__autor = autor
        self.__total_paginas = total_paginas
        self.__pagina_actual = 1  # El lector siempre inicia en la página 1

    # --- MÉTODOS DE NAVEGACIÓN ---

    def avanzar_paginas(self, paginas):
        """Avanza el marcador de lectura validando el límite superior."""
        nueva_pagina = self.__pagina_actual + paginas
        if nueva_pagina <= self.__total_paginas:
            self.__pagina_actual = nueva_pagina
            print(f"Has avanzado a la página {self.__pagina_actual}.")
        else:
            raise ValueError(f"Error: No puedes avanzar a la página {nueva_pagina}. El libro solo tiene {self.__total_paginas} páginas.")

    def retroceder_paginas(self, paginas):
        """Retrocede el marcador de lectura validando el límite inferior."""
        nueva_pagina = self.__pagina_actual - paginas
        if nueva_pagina >= 1:
            self.__pagina_actual = nueva_pagina
            print(f"Has retrocedido a la página {self.__pagina_actual}.")
        else:
            raise ValueError("Error: No puedes retroceder más allá de la página 1.")

    # --- MÉTODOS DE CONSULTA (Getters) ---

    def consultar_pagina_actual(self):
        return self.__pagina_actual

    def obtener_informacion_completa(self):
        return (f"Título: {self.__titulo}\n"
                f"Autor: {self.__autor}\n"
                f"Total de Páginas: {self.__total_paginas}\n"
                f"Página Actual: {self.__pagina_actual}")

# --- PRUEBA DE FUNCIONAMIENTO ---
try:
    mi_libro = Libro("Cien Años de Soledad", "Gabriel García Márquez", 496)
    print(mi_libro.obtener_informacion_completa())
    
    mi_libro.avanzar_paginas(50)
    mi_libro.retroceder_paginas(10)
    # mi_libro.avanzar_paginas(500)  # Esto lanzaría el error de límite superior
    
    print(f"\nEstado actual: Página {mi_libro.consultar_pagina_actual()}")
except ValueError as e:
    print(e)