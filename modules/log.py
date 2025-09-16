"""
Módulo para el logaritmo en base arbitraria.

Proporciona la función ``log(a, base)`` que calcula el logaritmo de
``a`` en la base especificada.  Si no se indica la base, se
utiliza la base 10 por defecto.  Se validan los dominios de
``a`` y de ``base`` para garantizar que el cálculo se realiza en
los reales.
"""

import math

def log(a: float, base: float = 10.0) -> float:
    """Calcula el logaritmo de ``a`` en la base ``base``.

    Args:
        a (float): El argumento del logaritmo; debe ser positivo.
        base (float, optional): La base del logaritmo; debe ser positiva y
            distinta de 1.  Por defecto es 10.

    Returns:
        float: El logaritmo de ``a`` en la base ``base``.

    Raises:
        ValueError: Si ``a`` <= 0, si ``base`` <= 0 o si ``base`` == 1.
    """
    if a <= 0:
        raise ValueError("El logaritmo está definido sólo para argumentos positivos")
    if base <= 0 or base == 1:
        raise ValueError("La base del logaritmo debe ser positiva y distinta de 1")
    return math.log(a, base)