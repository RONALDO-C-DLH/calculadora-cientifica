"""
Módulo para la raíz cúbica.

Define la función ``cbrt(a)`` que calcula la raíz cúbica real de un
número.  A diferencia de ``a ** (1/3)`` en Python, que devuelve
complejos para números negativos, esta función siempre devuelve la
raíz cúbica real, con el signo correspondiente.
"""

import math

def cbrt(a: float) -> float:
    """Devuelve la raíz cúbica real de ``a``.

    Args:
        a (float): El número del cual extraer la raíz cúbica.

    Returns:
        float: La raíz cúbica real de ``a``.
    """
    # El signo de la raíz depende del signo de ``a``
    if a == 0:
        return 0.0
    signo = 1.0 if a > 0 else -1.0
    return signo * abs(a) ** (1.0 / 3.0)