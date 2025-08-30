# Definicion clase base Animal
class Animal():
    def __init__(self, nombre):  # Constructor correctamente definido
        self.nombre = nombre

    # Metodo emitir_sonido
    def EmitirSonido(self):
        print(f"El animal {self.nombre} está haciendo un sonido")

    # Metodo Moverse
    def Moverse(self):
        print(f"El animal {self.nombre} se mueve")


# Clase Volador
class Volador():
    # Metodo Volar
    def Volar(self):
        print(f"{self.nombre} puede volar")


# Clase Nadador
class Nadador():
    # Metodo Nadar
    def Nadar(self):
        print(f"{self.nombre} puede nadar.")


# Clase Pajaro hereda de Animal y Volador
class Pajaro(Animal, Volador):
    # Redefinir metodo sonido
    def EmitirSonido(self):
        print(f"{self.nombre} hace: Pio, Pio")

    def Moverse(self):
        print(f"{self.nombre} puede volar.")


# Clase Pato hereda de Animal, Volador, y Nadador
class Pato(Animal, Volador, Nadador):
    # Metodo EmitirSonido
    def EmitirSonido(self):
        print(f"{self.nombre} hace: Cuac, Cuac")

    def Moverse(self):
        print(f"{self.nombre} puede nadar y volar.")


# Clase Perro hereda de Animal y Nadador
class Perro(Animal, Nadador):
    # Metodo EmitirSonido
    def EmitirSonido(self):
        print(f"{self.nombre} hace: Guau, Guau")

    def Moverse(self):
        print(f"{self.nombre} puede correr")


# Instancias de las clases
pajaro = Pajaro("Arturo")
pato = Pato("Montes")
perro = Perro("Lucas")

# Llamadas a los métodos de las instancias
pajaro.EmitirSonido()
pajaro.Moverse()
pajaro.Volar()  # Llamada corregida al método Volar()

pato.EmitirSonido()
pato.Moverse()

perro.EmitirSonido()
perro.Moverse()
