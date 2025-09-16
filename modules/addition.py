"""
Módulo de suma.

Contiene una función ``add(a, b)`` que devuelve la suma de ``a`` y
``b``.  Se utiliza internamente por el evaluador seguro, pero
también puede importarse y utilizarse de forma independiente.
"""

def add(a: float, b: float) -> float:
    """Devuelve la suma de dos números.

    Args:
        a (float): El primer sumando.
        b (float): El segundo sumando.

    Returns:
        float: ``a + b``.
    """
    return a + b