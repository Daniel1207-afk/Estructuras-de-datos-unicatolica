# Solicitar la cantidad de números
cantidad = int(input("¿Cuántos números desea introducir? "))

# Verificar que la cantidad sea mayor que 0
if cantidad > 0:
    suma = 0  # Variable para acumular la suma

    # Leer los números ingresados
    for i in range(cantidad):
        num = float(input(f"Ingrese el número {i + 1}: "))
        suma += num  # Acumular la suma

    # Calcular la media aritmética
    media = suma / cantidad
    print(f"La media aritmética de los números ingresados es: {media}")
else:
    print("Error: La cantidad de números debe ser mayor a 0.")
