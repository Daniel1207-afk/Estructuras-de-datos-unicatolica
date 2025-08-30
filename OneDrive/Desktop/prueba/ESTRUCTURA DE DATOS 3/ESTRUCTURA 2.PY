import heapq

def merge_sort(lista, clave):
    if len(lista) <= 1:
        return lista
    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio], clave)
    derecha = merge_sort(lista[medio:], clave)
    return merge(izquierda, derecha, clave)

def merge(izq, der, clave):
    resultado = []
    while izq and der:
        if izq[0][clave] < der[0][clave]:
            resultado.append(izq.pop(0))
        else:
            resultado.append(der.pop(0))
    return resultado + izq + der

def heap_sort(lista, clave):
    return [x for x in heapq.nsmallest(len(lista), lista, key=lambda x: x[clave])]

def quick_sort(lista, clave):
    if len(lista) <= 1:
        return lista
    pivote = lista[len(lista) // 2]
    menores = [x for x in lista if x[clave] < pivote[clave]]
    iguales = [x for x in lista if x[clave] == pivote[clave]]
    mayores = [x for x in lista if x[clave] > pivote[clave]]
    return quick_sort(menores, clave) + iguales + quick_sort(mayores, clave)

def busqueda_binaria(lista, clave, valor):
    izquierda, derecha = 0, len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio][clave] == valor:
            return lista[medio]
        elif lista[medio][clave] < valor:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return None

def imprimir_lista(empleados):
    print("\n===============================")
    print("   Lista de Empleados Ordenada")
    print("===============================")
    print(f"{'Nombre':<10} {'Edad':<5} {'Salario':<6}")
    print("-------------------------------")
    for e in empleados:
        print(f"{e['nombre']:<10} {e['edad']:<5} {e['salario']:<6}")
    print("===============================\n")

def mostrar_menu():
    empleados = [
        {"nombre": "Carlos", "edad": 29, "salario": 3000},
        {"nombre": "Ana", "edad": 25, "salario": 3500},
        {"nombre": "Luis", "edad": 32, "salario": 4000},
        {"nombre": "Marta", "edad": 28, "salario": 3200},
        {"nombre": "Pedro", "edad": 35, "salario": 4200},
        {"nombre": "Elena", "edad": 27, "salario": 2800},
        {"nombre": "Sofía", "edad": 30, "salario": 3100},
        {"nombre": "Javier", "edad": 26, "salario": 3300},
    ]
    while True:
        print("\n=======================================")
        print("   Bienvenido a la aplicación empresarial")
        print("=======================================")
        print("1. Ordenar por edad (Heap Sort)")
        print("2. Ordenar por nombre (Quick Sort)")
        print("3. Ordenar por salario (Merge Sort)")
        print("4. Buscar por edad (Búsqueda Binaria)")
        print("5. Buscar por salario (Búsqueda Binaria)")
        print("6. Salir")
        print("=======================================")
        opcion = input("Elija una opción: ")
        
        if opcion == "1":
            empleados = heap_sort(empleados, "edad")
            imprimir_lista(empleados)
        elif opcion == "2":
            empleados = quick_sort(empleados, "nombre")
            imprimir_lista(empleados)
        elif opcion == "3":
            empleados = merge_sort(empleados, "salario")
            imprimir_lista(empleados)
        elif opcion == "4":
            edad = int(input("Ingrese la edad a buscar: "))
            empleados = sorted(empleados, key=lambda x: x["edad"])
            resultado = busqueda_binaria(empleados, "edad", edad)
            print("Resultado:", resultado if resultado else "No encontrado")
        elif opcion == "5":
            salario = int(input("Ingrese el salario a buscar: "))
            empleados = sorted(empleados, key=lambda x: x["salario"])
            resultado = busqueda_binaria(empleados, "salario", salario)
            print("Resultado:", resultado if resultado else "No encontrado")
        elif opcion == "6":
            print("Gracias por usar la aplicación. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    mostrar_menu()

