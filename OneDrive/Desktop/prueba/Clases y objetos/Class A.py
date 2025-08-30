class A():
    def imprimir(self):
        print("Soy A")

class B(A):
    def imprimir(self):
        print("Soy B")

class C(A):
    def imprimir(self):
        print("Soy C")

class D(C,B):
    def imprimir(self):
        print("Soy D")

class E():
    def imprimir(self):
        print("Soy E")

class F(E):
    def imprimir(self):
        print("Soy F")

obj = B()
obj.imprimir()

A.imprimir(obj)

C.imprimir(obj)

D.imprimir(obj)

E.imprimir(obj)

F.imprimir(obj)

#Herencia mro
print(D.mro())

