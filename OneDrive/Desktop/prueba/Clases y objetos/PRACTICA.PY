#va a modelar los animales en un zoologico
#1. Crear 3 clases
#   1.1 Mamifero
#   1.2 Ave
#   1.3 Animal
#2 La clase "Animal" debe tener un metodo comer()
# La clase "Mamifero" debe tene un metodo amamantar()   
# La clase "Ave" debe tener un metodo volar()
#Crear una clase "Murcielago" que herede de Mamifero y Ave, por lo tanto debe ser capaz de amamantar y volar.
#6 verificar como cambia el orden de los metodos al usar el super().

class Animal():
    def comer (self):
        print("El animal esta comiendo")

class Mamifero(Animal):
    def amamantar (self):
        print("El mamifero esta amamantando")
    
    def comer (self):
        print("El mamifero esta comiendo alimento solido")

class Ave(Animal):
    def volar (self):
        print("El ave esta volando")

    def comer (self):
        print("El ave esta comiendo insectos")

class Murcielago(Mamifero,Ave):
    def amamantar (self):
        print("El murcielago esta amamantando")
        super().amamantar()
    def volar(self):
        print("El murcielago esta volando")
        
mamifero = Mamifero()
ave = Ave()
murcielago = Murcielago()

mamifero.comer()
ave.comer()
murcielago.comer()

mamifero.amamantar()
murcielago.amamantar()

ave.volar()
murcielago.volar()  


