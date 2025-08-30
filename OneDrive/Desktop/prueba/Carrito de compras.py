# Clase Producto
class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def subtotal(self):
        return self.precio * self.cantidad

    def __str__(self):
        return f"{self.nombre} - Precio: ${self.precio:.2f} - Cantidad: {self.cantidad} - Subtotal: ${self.subtotal():.2f}"

# Clase Carrito
class Carrito:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        for p in self.productos:
            if p.nombre.lower() == producto.nombre.lower():
                p.cantidad += producto.cantidad
                return
        self.productos.append(producto)

    def eliminar_producto(self, nombre):
        self.productos = [p for p in self.productos if p.nombre.lower() != nombre.lower()]

    def mostrar_total(self):
        total = sum(p.subtotal() for p in self.productos)
        print(f"\nTotal a pagar: ${total:.2f}")

    def mostrar_carrito(self):
        if not self.productos:
            print("\nEl carrito está vacío.")
        else:
            print("\nProductos en el carrito:")
            for p in self.productos:
                print(p)

# Script de simulación editable
def main():
    carrito = Carrito()

    while True:
        print("\n--- Menú del Carrito ---")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Mostrar carrito")
        print("4. Mostrar total")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            try:
                precio = float(input("Precio del producto: "))
                cantidad = int(input("Cantidad: "))
                nuevo_producto = Producto(nombre, precio, cantidad)
                carrito.agregar_producto(nuevo_producto)
                print(f"{nombre} agregado correctamente.")
            except ValueError:
                print("Error: precio y cantidad deben ser números válidos.")

        elif opcion == "2":
            nombre = input("Nombre del producto a eliminar: ")
            carrito.eliminar_producto(nombre)
            print(f"{nombre} eliminado si existía en el carrito.")

        elif opcion == "3":
            carrito.mostrar_carrito()

        elif opcion == "4":
            carrito.mostrar_total()

        elif opcion == "5":
            print("¡Gracias por usar el carrito de compras!")
            break

        else:
            print("Opción inválida. Por favor elige entre 1 y 5.")

if __name__ == "__main__":
    main()
