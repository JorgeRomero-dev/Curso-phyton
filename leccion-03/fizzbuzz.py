"""
LECCION 3 - Bucles: FizzBuzz

Imprime los numeros del 1 al 30, pero:
- Si el numero es divisible por 3, imprime "Fizz"
- Si es divisible por 5, imprime "Buzz"
- Si es divisible por 3 y por 5, imprime "FizzBuzz"
- Si no, imprime el numero.

Resultado esperado (primeros 15):
    1
    2
    Fizz
    4
    Buzz
    Fizz
    7
    8
    Fizz
    Buzz
    11
    Fizz
    13
    14
    FizzBuzz

Pistas:
- for numero in range(1, 31):   (el 31 NO se incluye)
- El operador % devuelve el resto: 9 % 3 == 0 significa "es divisible por 3".
- ORDEN IMPORTANTE: comprueba primero el caso divisible por 3 Y por 5.
  Si compruebas el 3 antes, nunca llegaras a "FizzBuzz".
"""

# Escribe tu codigo aqui debajo
for numero in range(1,31):
    if numero%3==0:
        print("Fizz")
    elif  numero%5==0:
        print("Buyzz")
    else:
        print(numero)