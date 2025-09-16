"""
Módulo para el logaritmo natural (base ``e``).

Proporciona la función ``ln(a)`` que calcula el logaritmo natural
(``math.log(a)`` en Python).  Valida que el argumento sea positivo.
"""

import math

def ln(a: float) -> float:
    """Calcula el logaritmo natural de ``a``.

    Args:
        a (float): El número del cual tomar el logaritmo natural.

    Returns:
        float: ``math.log(a)``.

    Raises:
        ValueError: Si ``a`` es menor o igual a cero.
    """
    if a <= 0:
        raise ValueError("El logaritmo natural está definido sólo para argumentos positivos")
    return math.log(a)