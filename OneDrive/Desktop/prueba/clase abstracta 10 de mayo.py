from abc import ABC, abstractmethod

class Animal (ABC):
    @abstractmethod
    def hacer_sonido (self):
        pass

class Gato (Animal):
    def hacer_sonido (self):
        return "Miua Miau"

object = Gato()
print (object.hacer_sonido())
