numero_magico = 12345679  

numero_usuario = input("Ingresa un número entre 1 y 9: ")

if numero_usuario.isdigit():

    numero_usuario = int(numero_usuario)
    if 1 <= numero_usuario <= 9:
      
        numero_usuario *= 9  

        
        numero_magico *= numero_usuario  

     
        print("El valor final del número mágico es:", numero_magico)
    else:
        print("Error: El número debe estar entre 1 y 9.")
else:
    print("Error: Debes ingresar un número válido.")