from figuras.figura import Figura

class Triangulo(Figura):
    def __init__(self):
        super().__init__()
        self.base = 0.0
        self.altura = 0.0
    
    def leerDatostriangulo(self):
        super().leerDatosfigura()          
        self.base = float(input("Base: "))
        self.altura = float(input("Altura: "))
    
    def calcularArea(self):
        return (self.base * self.altura) / 2
    
    def mostrarDatos(self):
        super().mostrarDatos()       
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print(f"Área: {self.calcularArea():.2f}")