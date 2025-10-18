class libro:
    def __init__(self, titulo, autor, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.disponible = disponible

    def alquilar(self):
        if self.disponible:
            self.disponible = False
            return True
        return False
        

   