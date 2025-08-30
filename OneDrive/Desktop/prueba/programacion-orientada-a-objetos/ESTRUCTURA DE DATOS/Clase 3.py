# Algoritmo de Ordenamiento por Inserción

def insercion(arr):
    """
    Ordena una lista usando el algoritmo de inserción.
    Complejidad: O(n^2) en el peor caso.
    """
    for i in range(1, len(arr)):
        clave = arr[i]  # Elemento actual a ser insertado en la parte ordenada
        j = i - 1
        while j >= 0 and arr[j] > clave:
            arr[j + 1] = arr[j]  # Desplaza elementos mayores a la derecha
            j -= 1
        arr[j + 1] = clave  # Inserta el elemento en la posición correcta
    return arr

# Algoritmo de Ordenamiento Burbuja
def burbuja(arr):
    """
    Ordena una lista usando el algoritmo de burbuja.
    Complejidad: O(n^2) en el peor caso.
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]  # Intercambia si están en orden incorrecto
    return arr

# Algoritmo de Ordenamiento por Selección
def seleccion(arr):
    """
    Ordena una lista usando el algoritmo de selección.
    Complejidad: O(n^2) en el peor caso.
    """
    n = len(arr)
    for i in range(n):
        min_idx = i  # Índice del menor elemento
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]  # Intercambia el menor elemento encontrado con el actual
    return arr

# Prueba de los algoritmos
datos = [64, 34, 25, 12, 22, 11, 90]
print("Inserción:", insercion(datos[:]))
print("Burbuja:", burbuja(datos[:]))
print("Selección:", seleccion(datos[:]))
