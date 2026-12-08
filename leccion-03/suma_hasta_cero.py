"""
LECCION 3 - Bucles: suma hasta cero (while)

Pide numeros al usuario y sumalos todos.
El programa termina cuando el usuario escribe 0.

Ejemplo:

    Numero (0 para terminar): 5
    Numero (0 para terminar): 10
    Numero (0 para terminar): 2
    Numero (0 para terminar): 0
    Suma total: 17

Pistas:
- Necesitas un acumulador que empiece en 0:  suma = 0
- while se repite mientras la condicion sea verdadera.
- Dentro del while tienes que VOLVER a pedir el numero,
  o el bucle no terminara nunca (bucle infinito).
- Para sumar: suma = suma + numero   (o, mas corto, suma += numero)
- Si te quedas atascado en un bucle infinito, pulsa Ctrl + C en la terminal.
"""

# Escribe tu codigo aqui debajo
suma = 0
numero = int(input("Numero (0 para terminar): "))

while numero != 0:
    suma = suma + numero
    numero = int(input("nuevo: "))
    pass

print(f"Suma total: {suma}")