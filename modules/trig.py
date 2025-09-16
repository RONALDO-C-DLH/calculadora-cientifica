"""
Módulo de funciones trigonométricas.

Agrupa funciones para seno, coseno, tangente y sus inversas.
Todas las funciones utilizan radianes como unidad de medida.

* ``sin(x)``: seno de ``x`` en radianes.
* ``cos(x)``: coseno de ``x`` en radianes.
* ``tan(x)``: tangente de ``x`` en radianes.  Devuelve un valor
  flotante que puede ser muy grande cerca de los ángulos de
  discontinuidad.
* ``asin(x)``: arco seno de ``x``.  El dominio es ``-1 <= x <= 1``.
* ``acos(x)``: arco coseno de ``x``.  El dominio es ``-1 <= x <= 1``.
* ``atan(x)``: arco tangente de ``x``.
"""

import math

def sin(x: float) -> float:
    """Devuelve el seno de ``x`` (radianes)."""
    return math.sin(x)

def cos(x: float) -> float:
    """Devuelve el coseno de ``x`` (radianes)."""
    return math.cos(x)

def tan(x: float) -> float:
    """Devuelve la tangente de ``x`` (radianes).

    Nota: la tangente tiene discontinuidades donde el coseno se anula,
    por lo que el resultado puede ser muy grande y cambiar de signo
    bruscamente.
    """
    return math.tan(x)

def asin(x: float) -> float:
    """Devuelve el arco seno (inverso del seno) de ``x`` en radianes.

    Args:
        x (float): El argumento.  Debe pertenecer al intervalo ``[-1, 1]``.

    Returns:
        float: Un valor en radianes tal que ``sin(resultado) == x``.

    Raises:
        ValueError: Si ``x`` está fuera del dominio.
    """
    if x < -1 or x > 1:
        raise ValueError("El argumento de asin debe pertenecer al intervalo [-1, 1]")
    return math.asin(x)

def acos(x: float) -> float:
    """Devuelve el arco coseno (inverso del coseno) de ``x`` en radianes.

    Args:
        x (float): El argumento.  Debe pertenecer al intervalo ``[-1, 1]``.

    Returns:
        float: Un valor en radianes tal que ``cos(resultado) == x``.

    Raises:
        ValueError: Si ``x`` está fuera del dominio.
    """
    if x < -1 or x > 1:
        raise ValueError("El argumento de acos debe pertenecer al intervalo [-1, 1]")
    return math.acos(x)

def atan(x: float) -> float:
    """Devuelve el arco tangente (inverso de la tangente) de ``x`` en radianes."""
    return math.atan(x)