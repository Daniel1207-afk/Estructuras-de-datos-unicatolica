"""
Segundo parcial - POO
Daniel Rodriguez Pelaez
408597
"""
#_____________________________________________________________________________________________#
#clases bases#

# Clase base Animal
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

# Clase Volador
class Volador:
    def volar(self):
        print(f"{self.nombre} puede volar.")

# Clase Nadador
class Nadador:
    def nadar(self):
        print(f"{self.nombre} puede nadar.")
#______________________________________________________________________________________________#
#Clases que heredan de las clases bases#

# Clase Pajaro que hereda de Animal y Volador
class Pajaro(Animal, Volador):
    def emitir_sonido(self):
        print(f"{self.nombre} dice: pío pío")
    
    def moverse(self):
        print(f"{self.nombre} Es un animal volador.")

# Clase Pato que hereda de Animal, Volador y Nadador
class Pato(Animal, Volador, Nadador):
    def emitir_sonido(self):
        print(f"{self.nombre} dice: cuac cuac")
    
    def moverse(self):
        print(f"{self.nombre} es un animal que puede volar y nadar.")

# Clase Perro que hereda de Animal y Nadador
class Perro(Animal, Nadador):
    def emitir_sonido(self):
        print(f"{self.nombre} dice: guau guau")
    
    def moverse(self):
        print(f"{self.nombre} Es un animal puede correr.")

# Instanciando los animales 
pajaro = Pajaro("Colibri")
pato = Pato("Mandarin")
perro = Perro("Bethonben")

# llamar métodos 
pajaro.emitir_sonido()  # pío pío
pajaro.moverse()        # volando
pajaro.volar()          # puede volar

pato.emitir_sonido()    # cuac cuac
pato.moverse()          # volando y nadando
pato.volar()            # puede volar
pato.nadar()            # puede nadar

perro.emitir_sonido()   # guau guau
perro.moverse()         # corriendo
perro.nadar()           # puede nadar

# Imprimiendo MRO de la clases
print(Pato.__mro__)
print(Pajaro.__mro__)
print(Perro.__mro__)