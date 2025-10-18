from Modelo.repositorio_libros import RepositorioLibros
from Vista.vista_consola import VistaConsola
from Controlador.controlador_biblioteca import ControladorBiblioteca

def main():
    vista = VistaConsola()
    repositorio = RepositorioLibros()
    controlador = ControladorBiblioteca(vista, repositorio)
    controlador.iniciar()

if __name__ == "__main__":
    main()