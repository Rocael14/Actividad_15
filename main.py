def menu():
    print("------- Menu -------")
    print("| 1. Suma          |")
    print("| 2. Resta         |")
    print("| 3. Dividir       |")
    print("| 4. Multiplicar   |")
    print("| 5. Salir         |")
    print("____________________")

def Suma():
    print("=== SUMA ===")
    confirmacion_primer_numero = 0
    confirmacion_segundo_numero = 0
    while confirmacion_primer_numero !=1:
        primer_numero = int(input("Digite el primer numero entero para sumar: (No se permite decimales como 1.2) "))
        confirmacion_primer_numero= int(input(f"Esta seguro del numero que ingreso {primer_numero}: (1. Si, 2. No) "))
    else:
        while confirmacion_segundo_numero !=1:
            segundo_numero = int(input("Digite el segundo numero entero para sumar: (No se permite decimales como 1.2) "))
            confirmacion_segundo_numero = int(input(f"Esta seguro del numero que ingreso {segundo_numero}: (1. Si, 2. No) "))
        else:
            print(f"Muy bien se realizo la suma de los numeros {primer_numero} y {segundo_numero}.")
            print(f"El resultado es {primer_numero+segundo_numero}.")





while True:
    menu()
    try:
        opcion = int(input("Selecciona una opcion: "))
        if opcion == 1:
            Suma()

    except Exception:
        print("Debe ingrear solo numeros enteros")
