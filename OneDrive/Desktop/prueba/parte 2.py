from abc import ABC, abstractmethod
import math

class Figura(ABC):
    @abstractmethod
    def calcular_area(self):
        pass

    def descripcion(self):
        return "Soy una figura geométrica"

    def mostrar_detalles(self):
        pass  

class Circulo(Figura):
    def __init__(self, radio):
        self.__radio = radio

    def __calcular_area(self):  
        return math.pi * self.__radio ** 2

    def calcular_area(self):  
        return self.__calcular_area()

    def descripcion(self):
        return "Soy un círculo"

    def mostrar_detalles(self):  
        print("Radio:", self.__radio)
        print("Área:", self.__calcular_area())

class Cuadrado(Figura):
    def __init__(self, lado):
        self.__lado = lado

    def calcular_area(self):
        return self.__lado ** 2

    def descripcion(self):
        return "Soy un cuadrado"

    def mostrar_detalles(self):
        print("Lado:", self.__lado)
        print("Área:", self.calcular_area())

class Triangulo(Figura):
    def __init__(self, base, altura):
        self.__base = base
        self.__altura = altura

    def calcular_area(self):
        return (self.__base * self.__altura) / 2

    def descripcion(self):
        return "Soy un triángulo"

    def mostrar_detalles(self):
        print("Base:", self.__base)
        print("Altura:", self.__altura)
        print("Área:", self.calcular_area())

# Lista de figuras
figuras = [Circulo(3), Cuadrado(4), Triangulo(10, 5)]

# Prueba 
for figura in figuras:
    print(figura.descripcion())
    figura.mostrar_detalles()
    print("---")
