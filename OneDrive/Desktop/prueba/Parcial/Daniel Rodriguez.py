class Terrestre:
    def __init__(self, marca, modelo, ruedas):
        self.__marca = marca
        self.__modelo = modelo
        self.__ruedas = ruedas

    # Getter para marca
    @property
    def marca(self):
        return self.__marca

    # Setter para marca
    @marca.setter
    def marca(self, valor):
        self.__marca = valor

    # Getter para modelo
    @property
    def modelo(self):
        return self.__modelo

    # Setter para modelo
    @modelo.setter
    def modelo(self, valor):
        self.__modelo = valor

    # Getter para ruedas
    @property
    def ruedas(self):
        return self.__ruedas

    # Setter para ruedas
    @ruedas.setter
    def ruedas(self, valor):
        self.__ruedas = valor


class Maritimo:
    def __init__(self, marca, modelo, eslora):
        self.__marca = marca
        self.__modelo = modelo
        self.__eslora = eslora

    # Getter para marca
    @property
    def marca(self):
        return self.__marca

    # Setter para marca
    @marca.setter
    def marca(self, valor):
        self.__marca = valor

    # Getter para modelo
    @property
    def modelo(self):
        return self.__modelo

    # Setter para modelo
    @modelo.setter
    def modelo(self, valor):
        self.__modelo = valor

    # Getter para eslora
    @property
    def eslora(self):
        return self.__eslora

    # Setter para eslora
    @eslora.setter
    def eslora(self, valor):
        self.__eslora = valor


class Anfibio(Terrestre, Maritimo):
    def __init__(self, marca, modelo, ruedas, eslora):
        Terrestre.__init__(self, marca, modelo, ruedas)
        Maritimo.__init__(self, marca, modelo, eslora)

    def mostrar_mro(self):
        print("MRO:", Anfibio.__mro__)


# Crea objetos y muestra información
# Vehículo terrestre
terrestre = Terrestre("Toyota", "Hilux", 4)
print("Vehículo terrestre:")
print(f"Marca: {terrestre.marca}, Modelo: {terrestre.modelo}")
print(f"Cantidad de ruedas: {terrestre.ruedas}\n")

# Vehículo marítimo
maritimo = Maritimo("Yamaha", "WaveRunner", 3.2)
print("Vehículo marítimo:")
print(f"Marca: {maritimo.marca}, Modelo: {maritimo.modelo}")
print(f"Eslora: {maritimo.eslora} metros\n")

# Vehículo anfibio
anfibio = Anfibio("Gibbs", "Quadski", 4, 1.8)
print("Vehículo anfibio:")
print(f"Marca: {anfibio.marca}, Modelo: {anfibio.modelo}")
print(f"Cantidad de ruedas: {anfibio.ruedas}")
print(f"Eslora: {anfibio.eslora} metros\n")

#  MRO
anfibio.mostrar_mro()


