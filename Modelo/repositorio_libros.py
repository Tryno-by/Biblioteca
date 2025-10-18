from Modelo.libro import libro

class RepositorioLibros:
    def __init__(self):
        self.libros = [
            libro("Cien Años de Soledad", "Gabriel García Márquez"),
            libro("Don Quijote de la Mancha", "Miguel de Cervantes"),   
            libro("La Sombra del Viento", "Carlos Ruiz Zafón"),
        ]
    
    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                return libro
        return None