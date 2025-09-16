"""
Módulo de exponenciación.

Define la función ``power(a, b)`` que calcula ``a`` elevado a la
potencia ``b``.  Utiliza el operador de potencia de Python
(``**``) para efectuar el cálculo y permite exponentes reales.
"""

def power(a: float, b: float) -> float:
    """Calcula ``a`` elevado a la potencia ``b``.

    Args:
        a (float): La base.
        b (float): El exponente.

    Returns:
        float: ``a ** b``.
    """
    return a ** b