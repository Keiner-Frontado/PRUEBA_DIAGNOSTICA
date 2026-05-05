# PRUEBA DIAGNOSTICA LENGUAJES Y COMPILADORES
### **Alumno:** Keiner Frontado - V32059780

La prueba diagnostica fue concretada con el lenguaje de programación Python siguiendo los lineamientos establecidos en el documento y con ciertas libertades en cuanto a requerimientos de cada uno para su debido funcionamiento. Los scripts de python se encuentran en cada carpeta del problema correspondiente.

El video de la defensa se encuentra en el siguiente vinculo a [Youtube](https://www.youtube.com/watch?v=AQXqVsK6CGI "DEFENSA KEINER FRONTADO").

## [Problema 1](problema-1/problema_1.py)

```1) Dado una cadena de expresión aritmética imprima cada componente según su clasificación
( NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR).
Reglas:
NUMERO: debe ser un entero o un real con el “.”, como marcador de decimales, sin signo
OPERANDO: no debe tener espacios ni iniciar con un numero (VALOR, A, B, CONT)
OPERADOR: + - * /
Ejemplo de salida para "12+ 3 * (4)":
Salida:
NUMERO 12 OPERADOR + NUMERO 3 OPERADOR * PAREN_IZQ (
NUMERO 4 PAREN_DER ) PARÉNTESIS BALANCEADOS.
``` 
## [Problema 2](problema-2/problema_2.py)
```
2) Dado una cadena C, valide si C se encuentra en notación FEN (Forsyth-Edwards Notation), Forsyth–
Edwards Notation. FEN (Wikipedia, 2025).
```
## [Problema 3](problema-3/problema_3.py)
```
3) Escriba un código que verifique si se cumple la conjetura de collatz en enteros de un intervalo [p,q]. La
conjetura indica que para cualquier número entero positivo n se aplica:
Si n es par → n = n / 2, Si n es impar → n = 3n + 1,
Ejemplo: 6 ≤ n ≤ 8
n=6: 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1
n=7: 7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
n=8: 8 → 4 → 2 → 1
Demostrado...
Regla q ≥ 100p para poder aplicar la demostración.
```
## Requerimientos
- [Python 3](https://www.python.org/downloads/release/python-3144/)

## Pasos para la ejecución
Es necesario ejecutar el script correspondiente, puede ejecutarse el archivo python realizando doble click al documento una vez descargado o desde la terminal rapidamente de la siguiente forma:

- `py (raiz del repositorio)\problema-X\problema_X.py`
- `python3 (raiz del repositorio)\problema-X\problema_X.py`

