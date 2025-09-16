"""
Módulo para la raíz cuadrada.

Contiene la función ``sqrt(a)`` que calcula la raíz cuadrada de un
número no negativo ``a``.  Si ``a`` es negativo se lanzará un
``ValueError`` para indicar que el dominio es inválido en el ámbito
de los números reales.
"""

import math

def sqrt(a: float) -> float:
    """Calcula la raíz cuadrada de ``a``.

    Args:
        a (float): El número del cual calcular la raíz cuadrada.  Debe ser
            mayor o igual a cero en el dominio real.

    Returns:
        float: ``math.sqrt(a)``.

    Raises:
        ValueError: Si ``a`` es negativo.
    """
    if a < 0:
        raise ValueError("La raíz cuadrada solo está definida para números no negativos en el dominio real")
    return math.sqrt(a)