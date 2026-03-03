class Figura(object):
    def __init__(self):
        self.nombre = ""
        self.color = ""
    
    def leerDatosfigura(self):
        self.nombre = input("Nombre: ")
        self.color = input("Color: ")
    
    def mostrarDatos(self):
        print(self.nombre, self.color)
     