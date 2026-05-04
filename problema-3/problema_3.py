# CONJETURA DE COLLATZ

def collatz(n):
    if n % 2 == 0:
        return n // 2
    else:
        return 3 * n + 1

def recursiva_collatz(n):
    print( n , end="")
    if n == 1:
        print("\n——————————————————")
        return
    else:
        print(" -> ", end="")
        return recursiva_collatz(collatz(n))

def main():
    intervalo = input("Ingrese un intervalo [p,q]: ").split(",")
    p = int(intervalo[0])
    q = int(intervalo[1])

    if p < 1 or q < 1:
        print("Los números deben ser enteros positivos.")
        return
    if p > q:
        print("El primer número debe ser menor o igual al segundo.")
        return
    
    if q < 100*p:
        print("El segundo número debe ser al menos 100 veces mayor que el primero.")
        return
    
    print("\n——————————————————\n")
    for i in range(p, q + 1):
        print(f"Secuencia de Collatz para {i}:")
        recursiva_collatz(i)

if __name__ == "__main__":
    main()

