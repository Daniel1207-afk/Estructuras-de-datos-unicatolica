
# Programa de operaciones con menú
print("----------------------------------------")
print("      MENÚ DE OPERACIONES")
print("----------------------------------------")

# Entrada de números
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

# Mostrar opciones del menú
print("\n----------------------------------------")
print("Seleccione una opción:")
print("1. Sumar los dos números")
print("2. Restar el segundo número al primero")
print("3. Multiplicar los dos números")
print("----------------------------------------")

# Leer la opción del usuario
opcion = input("Ingrese su opción: ")

# Ejecutar la operación según la opción elegida
if opcion == "1":
    print(f"La suma es: {num1 + num2}")
elif opcion == "2":
    print(f"La resta es: {num1 - num2}")
elif opcion == "3":
    print(f"La multiplicación es: {num1 * num2}")
else:
    print("Opción no válida. Por favor, seleccione 1, 2 o 3.")
