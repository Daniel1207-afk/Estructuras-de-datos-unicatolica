class persona():
  
    #Constructor
    def __init__(self, nombre,edad,altura):
       self.nombre = nombre
       self.edad = edad
       self.altura = altura
    #Metodos con def
    def saludar (self):
       print(f"{self.nombre}esta saludando")
    #Mostrar informacion
    def  mostraroinformacion(self):
       print(f"nombre:{self.nombre}")
       print(f"edad:{self.edad} años")
       print(f"altura:{self.altura} m")
    #Atributos
    nombre="Daniel"
    edad= 18
    altura=1.79

#Main
nombre=input("Digite su nombre:")
edad=input("Digite su edad:")
altura=input("Digite su altura en m:")


Persona1 = persona(nombre,edad,altura)
Persona2 = persona("Sebastian",18,1.75)
        

print(Persona1.nombre)
print(Persona2.nombre)

Persona1.mostraroinformacion()
Persona2.saludar()
