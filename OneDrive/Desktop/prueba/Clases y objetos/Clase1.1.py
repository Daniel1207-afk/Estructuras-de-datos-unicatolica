class Persona():
    
    #Constructor
    def _init_(self, nombre, edad, altura):
        self.nombre = nombre
        self.edad = edad
        self.altura = altura
    
    #Métodos
    def saludar(self):
        print(f"{self.nombre} está saludando")

    def mostrarInformacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Altura: {self.altura} m")
#Herencia
class Estudiante(Persona):
    def _init_(self, nombre, edad, altura,programa,semestre):
        super()._init_(nombre, edad, altura)
        self.programa=programa
        self.semestre=semestre
    
    def estudiar(self):
        print(f'{self.nombre} está estudiando....')


#Main
Persona1 = Estudiante("Sebastian",18,1.65,"Ingeniería de Sistemas","4")

Persona1.mostrarInformacion()
print(Persona1.programa)
Persona1.estudiar()

Persona2 = Persona("Sandra",32,1.58)
Persona2.saludar()