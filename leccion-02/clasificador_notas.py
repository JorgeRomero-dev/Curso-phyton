"""
LECCION 2 - Condicionales: clasificador de notas

Pide una nota entera entre 0 y 100 y muestra la calificacion:

- 90 o mas       -> "Excelente"
- 70 a 89        -> "Bien"
- 60 a 69        -> "Aprobado"
- menos de 60    -> "Reprobado"
- fuera de 0-100 -> "Nota invalida"

Ejemplo:

    Escribe tu nota (0-100): 85
    Bien

Pistas:
- Usa int(input(...)) para convertir el texto a numero entero.
- Usa if / elif / else. El codigo dentro de cada bloque va indentado (4 espacios).
- El orden importa: comprueba primero las condiciones mas exigentes.
- Para rangos encadenados: if nota >= 90: ... elif nota >= 70: ...
- Para validar antes de todo: if nota < 0 or nota > 100: ...
"""

# Escribe tu codigo aqui debajo
nota = int(input("Dame el valor de tu nota: "))
if nota < 0 or nota > 100:
    print("tu nota es invalida ")
elif nota >= 90:
    print("tu nota es exelente")
elif nota >= 70 and nota <= 89:
    print("bien")
elif nota >= 60 and nota <= 69:
    print("aprobado")
else:
    print("mala nota")
