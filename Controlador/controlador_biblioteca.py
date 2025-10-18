class ControladorBiblioteca:
    def __init__(self, vista, repositorio_libros):
        self.vista = vista
        self.repositorio_libros = repositorio_libros
    
    def iniciar(self):
        titulo = self.vista.solicitar_titulo()
        libro = self.repositorio_libros.buscar_libro(titulo)

        if libro:
            if libro.alquilar():
                self.vista.mostrar_mensaje(f"Has alquilado '{libro.titulo}' exitosamente.")
            else:
                self.vista.mostrar_mensaje(f"Lo siento, '{libro.titulo}' no está disponible para alquilar.")
        else:
            self.vista.mostrar_mensaje("El libro no se encontró en la biblioteca.")
