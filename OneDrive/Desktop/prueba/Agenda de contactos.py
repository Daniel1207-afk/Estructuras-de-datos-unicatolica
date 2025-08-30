# Clase Contacto
class Contacto:
    def __init__(self, nombre, telefono, email):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Teléfono: {self.telefono}")
        print(f"Email: {self.email}")

# Clase Agenda
class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar_contacto(self, contacto):
        # Verificar si el contacto ya existe (por nombre)
        for c in self.contactos:
            if c.nombre.lower() == contacto.nombre.lower():
                print("El contacto ya existe.")
                return
        self.contactos.append(contacto)
        print(f"Contacto '{contacto.nombre}' agregado exitosamente.")

    def buscar_contacto(self, nombre):
        for c in self.contactos:
            if c.nombre.lower() == nombre.lower():
                print("\n--- Contacto encontrado ---")
                c.mostrar_info()
                return
        print("Contacto no encontrado.")

    def eliminar_contacto(self, nombre):
        for c in self.contactos:
            if c.nombre.lower() == nombre.lower():
                self.contactos.remove(c)
                print(f"Contacto '{nombre}' eliminado correctamente.")
                return
        print("Contacto no encontrado.")

    def mostrar_contactos(self):
        if not self.contactos:
            print("La agenda está vacía.")
        else:
            print("\n--- Lista de Contactos ---")
            for c in self.contactos:
                c.mostrar_info()
                print("---------------------------")

# Script de menú interactivo
def main():
    agenda = Agenda()

    while True:
        print("\n--- Menú de Agenda de Contactos ---")
        print("1. Agregar contacto")
        print("2. Buscar contacto")
        print("3. Eliminar contacto")
        print("4. Mostrar todos los contactos")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ")

        if opcion == "1":
            nombre = input("Nombre del contacto: ")
            telefono = input("Teléfono del contacto: ")
            email = input("Email del contacto: ")
            nuevo_contacto = Contacto(nombre, telefono, email)
            agenda.agregar_contacto(nuevo_contacto)

        elif opcion == "2":
            nombre = input("Nombre del contacto a buscar: ")
            agenda.buscar_contacto(nombre)

        elif opcion == "3":
            nombre = input("Nombre del contacto a eliminar: ")
            agenda.eliminar_contacto(nombre)

        elif opcion == "4":
            agenda.mostrar_contactos()

        elif opcion == "5":
            print("¡Hasta luego!")
            break

        else:
            print("Opción inválida. Elige entre 1 y 5.")

if __name__ == "__main__":
    main()
