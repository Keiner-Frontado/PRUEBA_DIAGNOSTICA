# ALGORITMO PARA NOTACIÓN FEN

def validar_FEN_piezas(piezas : str):
    piezas_validas = "rnbqkpRNBQKP12345678/"
    for caracter in piezas:
        if caracter not in piezas_validas:
            print(f"Caracter inválido en la sección de piezas: {caracter}")
            return False
    return True

def validar_FEN_turno(turno : str):
    if turno == "w" or turno == "b":
        return True
    return False

def validar_FEN_enroque(enroque : str):
    char_enroque = "KQkq-"
    for caracter in enroque:
        if caracter not in char_enroque:
            print(f"Caracter inválido en la sección de enroque: {caracter}")
            return False
    return True

def validar_FEN_peon_al_paso(peon_al_paso : str):

    if peon_al_paso == '-':
        print("No hay peón al paso.")
        return True
    elif len(peon_al_paso) != 2:
        print(f"Longitud inválida en la sección de peón al paso: {peon_al_paso}")
        return False
    
    columna = peon_al_paso[0]
    fila = peon_al_paso[1]

    if columna < "a" or columna > "h":
        print(f"Columna inválida en la sección de peón al paso: {columna}")
        return False
    
    if fila < "1" or fila > "8":
        print(f"Fila inválida en la sección de peón al paso: {fila}")
        return False
    
    return True

def validar_FEN_reloj(contador : str):
    if not contador.isdigit():
        return False
    if int(contador) < 0:
        return False
    if int(contador) > 150:
        return False
    return True

def validar_FEN_contador_movimientos(contador_movimientos : str):
    if not contador_movimientos.isdigit():
        return False
    if int(contador_movimientos) < 1:
        return False
    return True

def separar_cadena(cadena : str):
    estructura_FEN = cadena.split(" ")
    print(estructura_FEN)

    piezas = estructura_FEN[0]
    turno = estructura_FEN[1]
    enroque = estructura_FEN[2]
    peon_al_paso = estructura_FEN[3]
    reloj = estructura_FEN[4]
    contador_movimientos = estructura_FEN[5]

    flag_piezas = validar_FEN_piezas(piezas)
    flag_turno = validar_FEN_turno(turno)
    flag_enroque = validar_FEN_enroque(enroque)
    flag_peon_al_paso = validar_FEN_peon_al_paso(peon_al_paso)
    flag_reloj = validar_FEN_reloj(reloj)
    flag_contador_movimientos = validar_FEN_contador_movimientos(contador_movimientos)

    print(f"Validez piezas: {flag_piezas}")
    print(f"Validez turno: {flag_turno}")
    print(f"Validez enroque: {flag_enroque}")
    print(f"Validez peon al paso: {flag_peon_al_paso}")
    print(f"Validez reloj medio movimiento: {flag_reloj}")
    print(f"Validez contador movimientos: {flag_contador_movimientos}")

    flag = flag_piezas and flag_turno and flag_enroque and flag_peon_al_paso and flag_reloj and flag_contador_movimientos

    return flag    


def main():
    cadena = input("Ingrese la notación FEN: ")
    if separar_cadena(cadena):
        print("La notación FEN es válida.")
    else:
        print("La notación FEN es inválida.")

if __name__ == "__main__":
    main()