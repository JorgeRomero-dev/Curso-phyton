"""
LECCION 4 - Funciones: calculadora

Objetivo: convertir operaciones sueltas en funciones reutilizables.

1. Define estas 4 funciones. Cada una recibe dos numeros y DEVUELVE el resultado:
   sumar(a, b), restar(a, b), multiplicar(a, b), dividir(a, b)

2. Pide al usuario dos numeros y una operacion (+, -, *, /).

3. Segun la operacion, llama a la funcion correspondiente y muestra el resultado.

Ejemplo:

    Primer numero: 8
    Segundo numero: 2
    Operacion (+, -, *, /): /
    Resultado: 4.0

Pistas:
- Modelo para la primera:
      def sumar(a, b):
          return a + b
- return devuelve el valor; print solo lo muestra. No son lo mismo.
- Para elegir la funcion:
      if operacion == "+":
          resultado = sumar(a, b)
- Bonus: si intentan dividir entre 0, muestra "No se puede dividir entre 0".
"""

# Escribe tu codigo aqui debajo
def suma(a,b):
    return a+b
def resta(a,b):
    return a-b
def multi(a,b):
    return a*b
def divi(a,b):
    return a /b
a=float(input("defina el primer numero: "))
b=float(input("defina el segundo numero: "))
print("------------------------------")
print("elija la operacion a requerir: ")
opcion=input("Eliga una opcion ( + - * /)")
if opcion == "+":
    print(suma(a,b))
elif opcion == "-":
    print(resta(a,b))
elif opcion== "*":
    print(multi(a,b))
elif opcion == "/":
    if b==0:
            print("Lo sentimos, no podemos dividir sobre ese numero ")
    else:
            print(divi(a,b))
else:
     print("no es ninguna opcion valida")
    

