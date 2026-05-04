# clasificar partes de operación aritmética

def validar_balanceo(cadena:str):
    parentesis = ""
    for char in cadena:
        if char == "(" or char == ")":
            parentesis += char
    balanceo = 0
    for char in parentesis:
        if char == "(":
            balanceo += 1
        elif char == ")":
            balanceo -= 1
        if balanceo < 0:
            print("ERROR:PAREN_NO_BALANCEADO", end=" ")
            return
    
    if balanceo > 0:
        print("ERROR:PAREN_NO_BALANCEADO", end=" ")

def validar_parentesis(char : str):
    if char == "(":
        print(f"PAREN_IZQ {char}", end=" ")
    elif char == ")":
        print(f"PAREN_DER {char}", end=" ")


def validar_operacion(operacion : str):
    operadores = "+-*/"
    temp = ""

    def f_temp(v_temp:str):
        nonlocal temp
        if v_temp.count(".") > 1 or v_temp.startswith(".") or v_temp.endswith("."):
            print(f"ERROR:NUMERO_NO_VALIDO {v_temp}", end=" ")

        print(f"NUMERO {v_temp}", end=" ")
        temp = ""


    for i,char in enumerate(operacion):

        if char.isspace():
            continue
        if char == ".":
            temp += char
            if i == len(operacion) - 1:
                f_temp(temp)
            continue

        if char == "(":
            print(f"PAREN_IZQ {char}", end=" ")
            continue
        elif char == ")":
            print(f"PAREN_DER {char}", end=" ")
            continue

        if char in operadores:
            if len(temp) > 0:
                f_temp(temp)
            print(f"OPERADOR {char}", end=" ")

        elif char.isdigit():
            temp += char
            if i == len(operacion) - 1:
                f_temp(temp)
            continue
        else:
            print(f"ERROR:NO_VALIDO {char}")
    
    validar_balanceo(operacion)


def main():
    operacion = input("Ingrese una operación aritmética: ")

    validar_operacion(operacion)

if __name__ == "__main__":
    main()

