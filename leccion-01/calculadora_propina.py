"""
LECCION 1 - Calculadora de propina

Objetivo: practicar input(), float(), operaciones y f-strings.

El programa debe:
1. Pedir el total de la cuenta (ej: 45.50)
2. Pedir el porcentaje de propina (ej: 15)
3. Mostrar la propina y el total a pagar.

Ejemplo esperado:

    Total de la cuenta: 45.50
    Porcentaje de propina: 15
    Propina: 6.83
    Total a pagar: 52.33

Pistas:
- input() SIEMPRE devuelve texto. Para hacer cuentas, conviertelo con float().
- Para mostrar 2 decimales usa un f-string asi: f"{valor:.2f}"
"""

# Escribe tu codigo aqui debajo
total = float(input("Total de la cuenta: "))
propina = float(input("cual es el porcentaje de propina: "))
totalpago = total + (total*propina/100)
print(totalpago)