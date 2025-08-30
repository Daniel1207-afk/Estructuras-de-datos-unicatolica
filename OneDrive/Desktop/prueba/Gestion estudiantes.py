# Clase base Persona
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")

# Subclase Estudiante
class Estudiante(Persona):
    def __init__(self, nombre, edad, codigo_estudiante):
        super().__init__(nombre, edad)
        self.codigo_estudiante = codigo_estudiante
        self.materias = []

    def agregar_materia(self, materia):
        self.materias.append(materia)
        print(f"Materia '{materia}' agregada exitosamente.")

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Código de Estudiante: {self.codigo_estudiante}")
        if self.materias:
            print("Materias inscritas:")
            for materia in self.materias:
                print(f"- {materia}")
        else:
            print("No tiene materias inscritas.")

# Subclase Profesor
class Profesor(Persona):
    def __init__(self, nombre, edad, asignatura, salario):
        super().__init__(nombre, edad)
        self.asignatura = asignatura
        self.salario = salario

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Asignatura: {self.asignatura}")
        print(f"Salario: ${self.salario:.2f}")

# Script interactivo
def main():
    estudiantes = []
    profesores = []

    while True:
        print("\n--- Sistema de Gestión de Estudiantes ---")
        print("1. Crear Estudiante")
        print("2. Agregar Materia a Estudiante")
        print("3. Mostrar Información de Estudiantes")
        print("4. Crear Profesor")
        print("5. Mostrar Información de Profesores")
        print("6. Salir")

        opcion = input("Elige una opción (1-6): ")

        if opcion == "1":
            nombre = input("Nombre del estudiante: ")
            try:
                edad = int(input("Edad del estudiante: "))
                codigo = input("Código del estudiante: ")
                nuevo_estudiante = Estudiante(nombre, edad, codigo)
                estudiantes.append(nuevo_estudiante)
                print(f"Estudiante '{nombre}' creado exitosamente.")
            except ValueError:
                print("Edad debe ser un número entero.")

        elif opcion == "2":
            if not estudiantes:
                print("No hay estudiantes registrados.")
            else:
                print("\nLista de estudiantes:")
                for idx, est in enumerate(estudiantes):
                    print(f"{idx + 1}. {est.nombre} ({est.codigo_estudiante})")
                try:
                    seleccion = int(input("Selecciona un estudiante (número): ")) - 1
                    if 0 <= seleccion < len(estudiantes):
                        materia = input("Nombre de la materia a agregar: ")
                        estudiantes[seleccion].agregar_materia(materia)
                    else:
                        print("Selección inválida.")
                except ValueError:
                    print("Debes escribir un número válido.")

        elif opcion == "3":
            if not estudiantes:
                print("No hay estudiantes registrados.")
            else:
                for est in estudiantes:
                    print("\n--- Información del Estudiante ---")
                    est.mostrar_info()

        elif opcion == "4":
            nombre = input("Nombre del profesor: ")
            try:
                edad = int(input("Edad del profesor: "))
                asignatura = input("Asignatura que enseña: ")
                salario = float(input("Salario: "))
                nuevo_profesor = Profesor(nombre, edad, asignatura, salario)
                profesores.append(nuevo_profesor)
                print(f"Profesor '{nombre}' creado exitosamente.")
            except ValueError:
                print("Edad debe ser un número entero y salario un número decimal.")

        elif opcion == "5":
            if not profesores:
                print("No hay profesores registrados.")
            else:
                for prof in profesores:
                    print("\n--- Información del Profesor ---")
                    prof.mostrar_info()

        elif opcion == "6":
            print("¡Saliendo del sistema de gestión! Hasta luego.")
            break

        else:
            print("Opción inválida. Por favor elige entre 1 y 6.")

if __name__ == "__main__":
    main()
