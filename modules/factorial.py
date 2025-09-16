"""
Módulo para el factorial.

Define la función ``factorial(n)`` que calcula el factorial de un
número entero no negativo.  Si el argumento no es un entero o es
negativo, se lanza un ``ValueError``.
"""

import math

def factorial(n: float) -> float:
    """Calcula el factorial de ``n``.

    Args:
        n (float): El número del cual calcular el factorial.  Debe ser
            un entero no negativo.

    Returns:
        int: ``math.factorial(int(n))``.

    Raises:
        ValueError: Si ``n`` no es un entero o si es negativo.
    """
    # Verificar que n es entero (dentro de una tolerancia)
    if int(n) != n:
        raise ValueError("El factorial sólo está definido para enteros no negativos")
    n_int = int(n)
    if n_int < 0:
        raise ValueError("El factorial sólo está definido para enteros no negativos")
    return math.factorial(n_int)