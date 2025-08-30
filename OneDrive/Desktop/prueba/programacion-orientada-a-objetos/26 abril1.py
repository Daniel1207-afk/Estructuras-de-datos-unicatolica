class persona:
    def _init_(self, *args):
        self.nombre = "Noname"
        self.edad = None 
        self.altura = None

    for arg in args:
        if isinstance(arg,srt):
            self.nombre =arg 
        elif isinstance(arg,int):
            self.edad=arg
        elif isinstance(arg,float):
            self.altura=arg

    def mostrar(self):
        print("Nombre:", self.nombre)
        if self.edad is not None:
            print("edad", self.edad)
        else: 
            print("edad: No especificada")
        if self.altura is not None:
            print("altura", self.altura)
        else: 
            print("Altura: No especificada")

Estudiante = persona("felipe", 20, 1.9)

Estudiante2 = persona("Ana")

Estudiante3 = persona("Daniel", 30, 1.8)