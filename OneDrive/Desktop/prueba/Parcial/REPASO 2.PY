from abc import ABC, abstractmethod  # Para Abstracción
# Abstracción
class Vehiculo(ABC):
    def __init__(self, marca, modelo):
        self._marca = marca  # Encapsulamiento
        self._modelo = modelo  # Encapsulamiento

    @abstractmethod
    def mostrar_detalles(self):
        """Método abstracto que debe implementarse en las clases hijas"""
        pass

    # Getters y Setters
    def get_marca(self):
        return self._marca

    def set_marca(self, marca):
        self._marca = marca

    def get_modelo(self):
        return self._modelo

    def set_modelo(self, modelo):
        self._modelo = modelo


# Herencia
class Coche(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)  # Llama al constructor de la clase padre
        self._puertas = puertas

    def mostrar_detalles(self):
        return f"Coche: {self._marca} {self._modelo}, Puertas: {self._puertas}"

    # Getter y Setter para puertas
    def get_puertas(self):
        return self._puertas

    def set_puertas(self, puertas):
        if puertas > 0:
            self._puertas = puertas
        else:
            raise ValueError("El número de puertas debe ser mayor que 0")


# Polimorfismo
class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self._cilindrada = cilindrada

    def mostrar_detalles(self):
        return f"Moto: {self._marca} {self._modelo}, Cilindrada: {self._cilindrada}cc"

    # Getter y Setter para cilindrada
    def get_cilindrada(self):
        return self._cilindrada

    def set_cilindrada(self, cilindrada):
        if cilindrada > 0:
            self._cilindrada = cilindrada
        else:
            raise ValueError("La cilindrada debe ser mayor que 0")


# Uso del código
if __name__ == "__main__":
    # Instancia de Coche
    mi_coche = Coche("Toyota", "Corolla", 4)
    print(mi_coche.mostrar_detalles())
    
    # Cambiar y acceder a los atributos con getter y setter
    mi_coche.set_marca("Honda")
    print("Marca actualizada:", mi_coche.get_marca())

    # Instancia de Moto
    mi_moto = Moto("Yamaha", "R1", 1000)
    print(mi_moto.mostrar_detalles())

    # Polimorfismo en acción
    vehiculos = [mi_coche, mi_moto]
    for vehiculo in vehiculos:
        print(vehiculo.mostrar_detalles())