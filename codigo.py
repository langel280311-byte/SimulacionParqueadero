# simulacion de parqueadero

#total_plazas= 10
#ocupadas= 5
#libres= 5

parqueadero= ["o", "o", "o", "o", "o", "l", "l", "l", "l", "l"]
print("parqueadero")

print("cantidad de plazas: ", len(parqueadero))

while True:
    print("--------MENU-------")
    print("1. ver parqueadero")
    print("2. ingresar vehiculo")
    print("3. retirar vehiculo")
    print("4. salir")

    opcion= input("elige una opcion: ")


    if opcion== "1":
        print(parqueadero)
    elif opcion== "2":
        
        for i in range(len(parqueadero)):
            if parqueadero[i]=="l":
                parqueadero.remove("l")
                parqueadero.insert(0,"o")
                break

        print("vehiculo ingresado")
    elif opcion== "3":
        for i in range(len(parqueadero)):
            if parqueadero[i]=="o":
                parqueadero.remove("o")
                parqueadero.append("l")
                break
        print("vehiculo retirado")
        


    elif opcion== "4":
        print("salir")
        break

else:
    print ("opcion invalida")



