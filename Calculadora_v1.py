def calculadora():
    print("Calculadora sencilla en Python")
    print("Operaciones disponibles: +  -  *  /")

    try:
        num1 = float(input("Ingresa el primer número: "))
        oper = input("Ingresa la operación (+, -, *, /): ")
        num2 = float(input("Ingresa el segundo número: "))

        if oper == "+":
            resultado = num1 + num2
        elif oper == "-":
            resultado = num1 - num2
        elif oper == "*":
            resultado = num1 * num2
        elif oper == "/":
            if num2 == 0:
                return "Error: no se puede dividir entre cero."
            resultado = num1 / num2
        else:
            return "Operación no válida."

        return f"Resultado: {resultado}"
    
    except ValueError:
        return "Error: debes ingresar números válidos."

print(calculadora())

