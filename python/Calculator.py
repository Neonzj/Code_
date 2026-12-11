def calculadora():
    print("Opciones a calcular:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Ingrese una opción: ")

    if opcion == "5":
        return "Hasta luego"

    if opcion not in ("1", "2", "3", "4"):
        return "Error: opción no válida"

    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))

    if opcion == "1":
        r = num1 + num2
    elif opcion == "2":
        r = num1 - num2
    elif opcion == "3":
        r = num1 * num2
    else:
        if num2 == 0:
            return "Error: no se puede dividir entre cero"
        r = num1 / num2

    return f"El resultado es: {r}"


print(calculadora())