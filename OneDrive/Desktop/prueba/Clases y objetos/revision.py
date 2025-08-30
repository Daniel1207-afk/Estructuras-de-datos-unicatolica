from enum import Enum

class TipoCombustible(Enum):
    GASOLINA = "Gasolina Corriente"
    DIESEL = "Dielel"
    ELECTRICO = "Electrico"



class Vehiculos:
    def _init_(self, marca, modelo, motor, tipo_combustible, num_puertas, num_asientos, vel_maxima, color, vel_actual):
        self.marca = marca
        self.modelo = modelo
        self.motor = motor
        self.tipo_combustible = tipo_combustible
        self.num_puertas = num_puertas
        self.num_asientos = num_asientos
        self.vel_maxima = vel_maxima
        self.color = color
        self. vel_actual = 0
    
    def imprimir (self):
        print (f"La marca del vehiculo es {self.marca}")
        print (f"El modelo del vehiculo es {self.modelo}")
        print (f"El color del vehiculo es {self.color}")
        print (f"El vehiculo tiene un motor de {self.motor} cc")
        print (f"El tipo de combustible que utiliza el vehiculo es{self.tipo_combustible.value}")
        print (f"El vehiculo tiene {self.num_puertas} puertas")
        print (f"El vehiculo tiene {self.num_asientos} asientos")
        print (f"La velocidad maxima del vehiculo es {self.vel_maxima} Km/h")
        print (f"La velocidad actual del vehiculo es {self.vel_actual} Km/h")
    
    def acelerar (self, incremento_vel):
        if self.vel_actual + incremento_vel > self.vel_maxima:
            print ("El vehiculo no puede ir a esa velocidad, sobrepasa su limite de velocidad")
        else:
            print (f"La velocidad actual del vehiculo es {self.vel_actual} Km/h")

    def desacelerar (self, decremento_vel):
        if self.vel_actual - decremento_vel < 0:
            print ("No se puede desacelerar a una velocidad negativa")
        else:
            print (f"La velocidad actual del vehiculo es {self.vel_actual} Km/h")
    
    def frenar (self):
        self.vel_actual = 0
        print (f"El vehiculo ha frenado, su velocidad actual es {self.vel_actual} Km/h")
    
    def tiempo_llegada (self, distancia):
        if self.vel_actual == 0:
            print ("El vehiculo se ha detenido, por lo tanto no se puede calcular su tiempo de llegada")
        else:
            tiempo = distancia / self.vel_actual
            print (f"El vehiculo se demorara {tiempo:.0f} en recorrer {distancia} Km")

def main ():
    auto1 = Vehiculos("BMW", 2011, 4000, TipoCombustible.GASOLINA, 2, 5, 290, "gris")

    auto1.imprimir()