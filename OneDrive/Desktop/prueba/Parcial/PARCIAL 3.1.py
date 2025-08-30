from abc import ABC, abstractmethod  # Para abstracción

# Clase abstracta Motor
class Motor(ABC):
    def __init__(self, potencia):
        self.__potencia = potencia  # Encapsulamiento

    @abstractmethod
    def mostrar_detalles(self):
        """Implementación para las clases hijas"""
        pass

    # Getter y Setter para potencia
    @property
    def potencia(self):
        return self.__potencia

    @potencia.setter
    def potencia(self, potencia):
        self.__potencia = potencia


# Clase abstracta Chasis
class Chasis(ABC):
    def __init__(self, tipo):
        self.__tipo = tipo  # Encapsulamiento

    @abstractmethod
    def mostrar_detalles(self):
        """Implementación para las clases hijas"""
        pass

    # Getter y Setter para tipo
    @property
    def tipo(self):
        return self.__tipo

    @tipo.setter
    def tipo(self, tipo):
        self.__tipo = tipo


# Clase derivada Vehiculo
class Vehiculo(Motor, Chasis):
    def __init__(self, potencia, tipo_chasis, marca):
        Motor.__init__(self, potencia)  # Inicializar clase Motor
        Chasis.__init__(self, tipo_chasis)  # Inicializar clase Chasis
        self.__marca = marca  # Encapsulamiento

    def mostrar_detalles(self):
        return (
            f"Vehículo: Marca {self.__marca}, Potencia {self.potencia}, "
            f"Tipo de Chasis {self.tipo}"
        )

    # Getter y Setter para marca
    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self, marca):
        self.__marca = marca


# Función principal
def main():
    print("Ingrese los detalles del vehículo:")

    # Solicitar datos al usuario
    marca = input("Ingrese la marca del vehículo: ")
    potencia = input("Ingrese la potencia del motor: ")
    tipo_chasis = input("Ingrese el tipo de chasis del vehículo: ")

    # Crear una instancia de Vehículo
    mi_vehiculo = Vehiculo(potencia, tipo_chasis, marca)

    # Mostrar detalles del vehículo
    print("\nDetalles del vehículo ingresado:")
    print(mi_vehiculo.mostrar_detalles())

    # Modificar datos del vehículo
    print("\nAhora, actualice los datos del vehículo:")
    mi_vehiculo.marca = input("Ingrese la nueva marca: ")
    mi_vehiculo.potencia = input("Ingrese la nueva potencia del motor: ")
    mi_vehiculo.tipo = input("Ingrese el nuevo tipo de chasis: ")

    # Mostrar detalles actualizados del vehículo
    print("\nDetalles actualizados del vehículo:")
    print(mi_vehiculo.mostrar_detalles())


# Garantizar que el código solo se ejecute si el archivo es ejecutado directamente
if __name__ == "__main__":
    main()
