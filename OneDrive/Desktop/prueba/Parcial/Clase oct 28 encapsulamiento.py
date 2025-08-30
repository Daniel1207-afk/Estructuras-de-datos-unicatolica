# Clase Octubre 28
# Encapsulamiento - Metodo GET y SET
class Persona():
    # Constructor 
    def __init__(self,nombre, id, edad):
        #Atributos
        self.__nombre=nombre
        self.id=id
        self.edad=edad
    def mostrarInformacion(self):
        print(f"Nombre:{self.Nombre}")
        print(f"Numero de identificacion:{self.id}")
        print(f"Edad:{self.edad}")

    #Setter y Getter

    #Get
    @property  
    def Nombre (self):
        return self.__nombre
    
    #Set
    @Nombre.setter
    def Nombre(self,nuevo_nombre):
        self.__nombre=nuevo_nombre
    
    def id(self):
        return self.__id 
    
    @property  
    def id (self):
        return self.__id
    
    @id.setter
    def id(self,id):
        self.__id=id
    

#print("sergio.nomnbre")
Sergio = Persona("Juan",1114000063,18) 
#Sergio.mostrarInformacion()
#Sergio.Nombre="Andres"
#Sergio.mostrarInformacion()
print (Sergio.id)
Sergio.id = 1152190052
print(Sergio.id)


#con get y set
#Crear una clase que se llame cuenta bancaria con atributos 
# nombre titular 
# numero de la cuenta 11 digitos 
# tipo de cuenta
# saldo privado
# METODOS
#Informacion de la cuenta
#Consultar saldo
#Consignar
#Retirar