"""
Módulo de la función exponencial ``e**x``.

Define la función ``exp(x)`` que devuelve la exponencial de ``x``,
es decir ``math.exp(x)``.  Esta función forma parte de las
operaciones permitidas por la calculadora científica.
"""

import math

def exp(x: float) -> float:
    """Devuelve ``e`` elevado a ``x``.

    Args:
        x (float): El exponente al que elevar ``e``.

    Returns:
        float: ``math.exp(x)``.
    """
    return math.exp(x)