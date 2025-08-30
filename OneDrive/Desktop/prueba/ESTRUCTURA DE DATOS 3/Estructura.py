def diferencia(a, b):
    if a < b:
        a, b = b, a  # Asegurarse de que a sea el número mayor
    
    contador = 0
    while b < a:
        b += 1
        contador += 1
    
    return contador

# Ejemplo de uso
num1 = 10
num2 = 4
print(f"La diferencia entre {num1} y {num2} es: {diferencia(num1, num2)}")