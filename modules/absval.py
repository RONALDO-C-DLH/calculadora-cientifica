"""
Módulo para el valor absoluto.

Define ``absval(x)`` que devuelve el valor absoluto de ``x``.  Es
una simple envoltura de la función built-in ``abs()`` para que el
evaluador seguro pueda exponerla como una función dentro de las
expresiones.
"""

def absval(x: float) -> float:
    """Devuelve el valor absoluto de ``x``.

    Args:
        x (float): El número del cual obtener el valor absoluto.

    Returns:
        float: ``abs(x)``.
    """
    return abs(x)