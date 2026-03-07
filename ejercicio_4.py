"""
GRUPO A - Ejercicio 4

Instrucciones:
  a) Identifique y explique el error. ¿Por qué ocurre?
  b) Indique si el paradigma es Imperativo o Declarativo y justifique su respuesta.
"""

def actualizar_puntaje(puntaje):
    puntaje = puntaje + 10
    print(f"Puntaje actual: {puntaje}")
    return puntaje


puntaje = 0
actualizar_puntaje(puntaje)