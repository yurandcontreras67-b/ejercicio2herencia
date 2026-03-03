from figuras.circulo import Circulo
from figuras.triangulo import Triangulo

def menuPrincipal():
    while True:
        print(" \n------ Menú principal --------")
        print("1.- Crear Círculo")
        print("2.- Crear Triángulo")
        print("3.- Salir")
        
        op = int(input("Elija la opción deseada: "))
        print()
        
        match(op):
            case 1:
                c = Circulo()
                c.leerDatosfigura()
                c.leerDatosciculo()
                c.mostrarDatos()
                print("Círculo creado correctamente.\n")

            case 2:
                t = Triangulo()
                t.leerDatosfigura()
                t.leerDatostriangulo()
                t.mostrarDatos()
                print("Triángulo creado correctamente.\n")

            case 3:
                print("Hasta pronto")
                break

            case _:
                print("Opción no válida\n")


if __name__ == "__main__":
    menuPrincipal()