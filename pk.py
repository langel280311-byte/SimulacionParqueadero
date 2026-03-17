def mostrar_parqueadero(parqueadero):
    print("\nEstado del parqueadero:")
    for i, puesto in enumerate(parqueadero):
        print(f"Puesto {i + 1}: {puesto}")
    print()


def guardar_placa(placa):
    with open("ingreso.txt", "a") as archivo:
        archivo.write(placa + "\n")


cupos = 10
parqueadero = ['vacio'] * cupos

while True:
    print("\n1. Ingresar carro")
    print("2. Retirar carro")
    print("3. Mostrar parqueadero")
    print("4. Salir")

    try:
        opcion = int(input("Escoge una opción: "))
    except ValueError:
        print("Por favor ingresa un número válido.")
        continue

    if opcion == 1:
        if 'vacio' in parqueadero:
            placa = input("Ingresa la placa: ").strip()

            if placa == "":
                print("La placa no puede estar vacía.")
            elif placa in parqueadero:
                print("El carro ya está ingresado.")
            else:
                index = parqueadero.index('vacio')
                parqueadero[index] = placa
                guardar_placa(placa)
                print("Carro ingresado correctamente.")
        else:
            print("¡Parqueadero lleno!")

        mostrar_parqueadero(parqueadero)

    elif opcion == 2:
        if parqueadero.count('vacio') < cupos:
            placa = input("Ingresa la placa a retirar: ").strip()

            if placa in parqueadero:
                index = parqueadero.index(placa)
                parqueadero[index] = 'vacio'
                print("Carro retirado correctamente.")
            else:
                print("El carro no está en el parqueadero.")
        else:
            print("El parqueadero está vacío.")

        mostrar_parqueadero(parqueadero)

    elif opcion == 3:
        mostrar_parqueadero(parqueadero)

    elif opcion == 4:
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida, intenta de nuevo.")