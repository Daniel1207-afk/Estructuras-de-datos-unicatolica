# Lista de ubicaciones disponibles
ubicaciones = [
    "Avenida Central",
    "Plaza Mayor",
    "Estación Norte",
    "Museo Nacional",
    "Universidad Central"
]

# Código 
codigo_usuario = "Rodriguez-00408597"

# Obtener el último dígito del código
ultimo_digito = int(codigo_usuario[-1])

# Seleccionar ubicaciones en índices pares o impares según el último dígito
if ultimo_digito % 2 == 0:
    ruta = [ubicaciones[i] for i in range(0, len(ubicaciones), 2)]
else:
    ruta = [ubicaciones[i] for i in range(1, len(ubicaciones), 2)]

# Mostrar la ruta seleccionada
print("\n📍 Ruta con ubicaciones en índices", "pares:" if ultimo_digito % 2 == 0 else "impares:")
print("🗺️ Ruta definida:")
for lugar in ruta:
    print(f"➡️ {lugar}")

# Simulación del recorrido
print("\n🛣️ Recorriendo ruta:")
print("🚗 Iniciando recorrido...\n")
for lugar in ruta:
    print(f"🛑 Llegaste a: {lugar}")

print("\n🏁 Fin del recorrido.")
