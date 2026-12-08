"""
LECCION 5 - Listas: lista de la compra

Pide productos al usuario hasta que escriba "fin".
Guarda cada producto en una lista y al final muestralos numerados.

Ejemplo:

    Producto (o "fin"): leche
    Producto (o "fin"): pan
    Producto (o "fin"): huevos
    Producto (o "fin"): fin

    Tu lista de la compra:
    1. leche
    2. pan
    3. huevos
    (3 productos)

Pistas:
- Crea una lista vacia:  compra = []
- Anade al final:        compra.append(producto)
- Para recorrer con numero de orden:
      for i, producto in enumerate(compra, start=1):
          print(f"{i}. {producto}")
- len(compra) te dice cuantos productos hay.
- Cuidado con el bucle infinito: pide el producto dentro del while.
"""

# Escribe tu codigo aqui debajo
compra=[]
producto = "x"
while True:
    producto = input("producto  (o fin): ")
    if producto == "fin":
            break
    compra.append(producto)
    
for i, producto in enumerate(compra, start=1):
    print(f"{i}. {producto}")