"""
Módulo de división.

Implementa la función ``divide(a, b)`` que calcula el cociente de
``a`` entre ``b``.  Realiza validaciones para evitar la división por
cero y devuelve un ``ValueError`` en ese caso.
"""

def divide(a: float, b: float) -> float:
    """Devuelve el cociente ``a / b``.

    Args:
        a (float): El dividendo.
        b (float): El divisor.  No puede ser cero.

    Returns:
        float: El resultado de ``a / b``.

    Raises:
        ValueError: Si ``b`` es cero.
    """
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b