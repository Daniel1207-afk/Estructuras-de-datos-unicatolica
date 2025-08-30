numeros = [1, 3, 6, 9]


while (True):
        num = int(input("Ingrese un número entero entre 0 y 9: "))
        if 0 <= num <= 9:
            break
        else:
            print("Error: El número debe estar entre 0 y 9.")
        continue
        print("Error: Debe ingresar un número entero válido.")


if num in numeros:
    print(f"¡El número {num} está en la lista!")
else:
    print(f"El número {num} NO está en la lista.")
