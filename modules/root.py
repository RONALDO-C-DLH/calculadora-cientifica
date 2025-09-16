"""
Módulo para raíces de grado ``n``.

Define la función ``root(a, n)`` que calcula la raíz ``n``-ésima de
``a`` en el dominio real.  Se admiten exponentes enteros mayores
que cero.  Si se solicita la raíz de un número negativo y ``n`` es
par, se lanza un ``ValueError`` ya que no existe una raíz real en
esos casos.
"""

def root(a: float, n: float) -> float:
    """Calcula la raíz ``n``-ésima de ``a``.

    Args:
        a (float): El número del cual se extraerá la raíz.
        n (float): El índice de la raíz.  Debe ser distinto de cero.

    Returns:
        float: La raíz ``n``-ésima de ``a``.

    Raises:
        ValueError: Si ``n`` es cero, si ``a`` es negativo y ``n`` es par.
    """
    # El índice de la raíz no puede ser cero
    if n == 0:
        raise ValueError("El índice de la raíz no puede ser cero")
    # Convertir n a número entero cuando sea prácticamente entero
    if int(n) == n:
        n_int = int(n)
    else:
        # Para raíces con exponente no entero se utiliza la definición general
        return a ** (1.0 / n)
    # Caso de raíz negativa con índice par
    if a < 0 and n_int % 2 == 0:
        raise ValueError("No hay raíz real para números negativos con índice par")
    signo = 1.0 if a >= 0 else -1.0
    return signo * abs(a) ** (1.0 / n_int)