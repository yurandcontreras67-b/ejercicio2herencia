from figuras.figura import Figura
import math

class Circulo(Figura):
    def __init__(self):
        super().__init__()
        self.radio = 0.0
    
    def leerDatosciculo(self):
        super().leerDatosfigura()          
        self.radio = float(input("Radio del círculo: "))
    
    def calcularArea(self):
        return math.pi * (self.radio ** 2)
    
    def mostrarDatos(self):
        super().mostrarDatos()       
        print(f"Radio: {self.radio}")
        print(f"Área: {self.calcularArea():.2f}")