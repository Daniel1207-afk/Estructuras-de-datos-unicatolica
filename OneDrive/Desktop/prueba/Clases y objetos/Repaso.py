class Vehiculo:
    # Atributos por defecto
    Marca = "mustang"
    Modelo = 2024
    Motor = 2.3
    Combustible = "premium"
    NumeroPuertas = 4
    CantidadAsientos = 4
    VelocidadMaxima = 267
    Color = "Negro"
    VelocidadActual = 100

    # Constructor
    def __init__(self, Marca, Modelo, Motor, Combustible, NumeroPuertas, CantidadAsientos, VelocidadMaxima, Color, VelocidadActual):
        self.Marca = Marca
        self.Modelo = Modelo
        self.Motor = Motor
        self.Combustible = Combustible
        self.NumeroPuertas = NumeroPuertas
        self.CantidadAsientos = CantidadAsientos
        self.VelocidadMaxima = VelocidadMaxima
        self.Color = Color
        self.VelocidadActual = VelocidadActual
    def mostrarinformacion(self):
        print(f"Marca:{self.Marca}")
        print(f"Modelo:{self.Modelo}")
        print(f"Motor:{self.Motor}Litros")
        print(f"Combustible:{self.Combustible}")