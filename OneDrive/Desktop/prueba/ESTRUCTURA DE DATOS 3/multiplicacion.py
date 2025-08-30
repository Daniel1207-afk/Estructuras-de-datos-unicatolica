def diferencia(a, b):
    if a < b:
        return diferencia(b, a)
    if b == 0:
        return a
    return diferencia(a ^ b, (~a & b) << 1)

# Ejemplo de uso
num1 = 10
num2 = 4
print(f"La diferencia entre {num1} y {num2} es: {diferencia(num1, num2)}")