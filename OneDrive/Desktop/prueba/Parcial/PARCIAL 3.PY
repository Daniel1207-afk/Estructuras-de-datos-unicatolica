from abc import ABC, abstractmethod  # Para Abstracción
# Abstracción
class Motor_chasis(ABC):
    def __init__(self, potencia, tipo_chasis):
        self._potencia = potencia  # Encapsulamiento
        self._tipo_chasis = tipo_chasis  # Encapsulamiento

    @abstractmethod
    def mostrar_detalles(self):
        """implementacion para las clases hijas"""
        pass

    # Getters y Setters
    def get_potencia(self):
        return self._potencia

    def set_potencia(self, potencia):
        self._potencia = potencia

    def get_tipo_chasis(self):
        return self._tipo_chasis

    def set_tipo_chasis(self, tipo_chasis):
        self._tipo_chasis = tipo_chasis


# Herencia
class Vehiculo(Motor_chasis):
    def __init__(self,potencia,tipo_chasis,marca):
        super().__init__(potencia, tipo_chasis,marca)  # Llama al constructor de la clase padre
        self._marca = marca
# Polimorfismo
    def mostrar_detalles(self):
        return f"Vehiculo: {self._marca} {self._potencia}, Cilindrada: {self._tipo_chasis}"

    # Getter y Setter para marca
    def get_marca(self):
        return self._marca

    def set_marca(self, marca):
        self._marca = marca

if __name__ == "__main__":
    # Instancia de Coche
    mi_vehiculo = Vehiculo("Toyota", "SUV", 200)
    print(mi_vehiculo.mostrar_detalles())
    
    #acceder a los atributos con getter y setter
    mi_vehiculo.set_marca("Honda")
    print("Marca actualizada:", mi_vehiculo.get_marca())
    # Polimorfismo en acción
    vehiculos = [mi_vehiculo]
    for vehiculo in vehiculos:
        print(vehiculo.mostrar_detalles())


       
