# Abstracción: Clase base simple
class Animal:
    def __init__(self, name):
        self._name = name  # Atributo protegido

    def make_sound(self):
        raise NotImplementedError("Este método debe ser implementado por una subclase")

# Encapsulamiento: Usando atributos privados con getters y setters
class Dog(Animal):
    def __init__(self, name, age):
        super().__init__(name)
        self.__age = age  # Atributo privado

    def make_sound(self):
        return "Woof!"

    # Getter para la edad
    def get_age(self):
        return self.__age
 
    # Setter para la edad=
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            raise ValueError("La edad debe ser mayor a 0")

# Herencia múltiple: Añadiendo habilidad extra
class Swimmer:
    def swim(self):
        return "Swimming in the water!"

class Duck(Animal, Swimmer):
    def make_sound(self):
        return "Quack!"

# Polimorfismo: Función simple que trabaja con cualquier animal
def animal_sound(animal):
    print(f"{animal._name} says: {animal.make_sound()}")

# Ejemplo de uso
if __name__ == "__main__":
    # Crear un perro
    dog = Dog("Buddy", 4)
    print(dog.get_age())  # 4
    dog.set_age(5)
    print(dog.get_age())  # 5
    animal_sound(dog)     # Buddy says: Woof!

    # Crear un pato
    duck = Duck("Donald")
    print(duck.swim())    # Swimming in the water!
    animal_sound(duck)    # Donald says: Quack!
