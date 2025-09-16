"""
Módulo de multiplicación.

Define la función ``multiply(a, b)`` que calcula el producto de
dos números.  Está pensada para su uso tanto por el evaluador seguro
como de manera directa en otros contextos.
"""

def multiply(a: float, b: float) -> float:
    """Devuelve el producto de ``a`` y ``b``.

    Args:
        a (float): Un factor.
        b (float): Otro factor.

    Returns:
        float: ``a * b``.
    """
    return a * b