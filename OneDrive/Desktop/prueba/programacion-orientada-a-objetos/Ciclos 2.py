# Programa para solicitar un número impar
while (True):
        num = int(input("Ingrese un número impar: "))
        if num % 2 != 0:  # Verifica si el número es impar
            print(f"¡Correcto! Has ingresado el número impar {num}.")
            break
        else:
            print("Error: El número ingresado es par. Inténtelo de nuevo.")
        continue
        print("Error: Debe ingresar un número entero válido.")
