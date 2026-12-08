"""
LECCION 5 - Diccionarios: agenda de contactos

1. Crea un diccionario con 3 contactos de ejemplo (nombre -> telefono).
2. Pide un nombre al usuario y muestra su telefono.
   Si no existe, muestra "Contacto no encontrado".
3. Bonus: permite anadir un contacto nuevo.

Ejemplo:

    agenda = {"Ana": "600111222", "Luis": "611333444"}

    Nombre a buscar: Ana
    El telefono de Ana es 600111222

Pistas:
- Para acceder:            agenda[nombre]
- Para comprobar si existe: if nombre in agenda:
- Para anadir:             agenda[nombre] = telefono
"""

# Escribe tu codigo aqui debajo
agenda = {"Ana": "600111222", "Luis": "611333444"}
while True:
    nombre = input("Nombre a buscar: ")
    if nombre in agenda:
        print(f"El telefono de {nombre} es {agenda[nombre]}")
    else:
        print("Contacto no encontrado")
        print("Desea crear un nuevo usuario? ")
        print("1. Si")
        print("2. No")
        print("3. Salir")
        opcion = input("")
        if opcion == "1":
            nuevo = input("digite el nombre de usuario: ")
            tel = input("digite el numero de telefono: ")
            agenda[nuevo]= tel
        elif opcion == "2":
            print("Saliendo....")
            continue        # sale del while
        elif opcion == "3":
            break             # sale del programa
        else:
             print("Opcion no valida")