
class Vehiculo:
    def __init__(self, color, ruedas):
        self.color = color
        self.ruedas = ruedas

    def mostrar_informacion(self):
        print(f"Color: {self.color}")
        print(f"Ruedas: {self.ruedas}")


class Coche(Vehiculo):
    def __init__(self, color, ruedas, velocidad, cilindrada):
        super().__init__(color, ruedas)
        self.velocidad = velocidad  
        self.cilindrada = cilindrada  

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Velocidad: {self.velocidad} km/h")
        print(f"Cilindrada: {self.cilindrada} cc")

class Camioneta(Coche):
    def __init__(self, color, ruedas, velocidad, cilindrada, carga):
        super().__init__(color, ruedas, velocidad, cilindrada)
        self.carga = carga  

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Capacidad de carga: {self.carga} kg")


class Bicicleta(Vehiculo):
    def __init__(self, color, ruedas, tipo):
        super().__init__(color, ruedas)
        self.tipo = tipo  

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Tipo de bicicleta: {self.tipo}")


class Motocicleta(Bicicleta):
    def __init__(self, color, ruedas, tipo, velocidad, cilindrada):
        super().__init__(color, ruedas, tipo)
        self.velocidad = velocidad
        self.cilindrada = cilindrada

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Velocidad: {self.velocidad} km/h")
        print(f"Cilindrada: {self.cilindrada} cc")


if __name__ == "__main__":
    coche = Coche("Rojo", 4, 180, 1600)
    coche.mostrar_informacion()

    print("\n---\n")

    camioneta = Camioneta("Blanco", 4, 140, 2000, 1000)
    camioneta.mostrar_informacion()

    print("\n---\n")

    bicicleta = Bicicleta("Azul", 2, "Deportiva")
    bicicleta.mostrar_informacion()

    print("\n---\n")

    motocicleta = Motocicleta("Negro", 2, "Urbana", 120, 500)
    motocicleta.mostrar_informacion()
