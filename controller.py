"""
Controlador de operaciones para la calculadora científica.

Este módulo define un mapeo de nombres de operaciones a funciones
específicas importadas de los módulos correspondientes.  El
controlador permite invocar operaciones de forma dinámica a partir
de una cadena de nombre de operación.

Aunque la interfaz gráfica utiliza el evaluador seguro para
evaluar expresiones completas, este controlador proporciona una
API explícita para invocar operaciones individuales (por ejemplo,
en pruebas unitarias o extensiones futuras).
"""

from typing import Any, Callable, Dict, Sequence

from .modules import (
    add, subtract, multiply, divide, power, sqrt, cbrt, root,
    log, ln, factorial, sin, cos, tan, asin, acos, atan, exp, absval,
)

# Mapeo de nombres de operación (en español y en inglés) a funciones
OPERATIONS: Dict[str, Callable[..., Any]] = {
    # Operaciones básicas
    "suma": add,
    "add": add,
    "resta": subtract,
    "subtract": subtract,
    "multiplicacion": multiply,
    "multiply": multiply,
    "multiplicación": multiply,
    "division": divide,
    "divide": divide,
    "potencia": power,
    "power": power,
    # Raíces
    "raiz_cuadrada": sqrt,
    "sqrt": sqrt,
    "raiz_cubica": cbrt,
    "cbrt": cbrt,
    "raiz": root,
    "root": root,
    # Logaritmos
    "log": log,
    "ln": ln,
    # Factorial
    "factorial": factorial,
    # Trigonometría directa
    "sin": sin,
    "cos": cos,
    "tan": tan,
    # Trigonometría inversa
    "asin": asin,
    "acos": acos,
    "atan": atan,
    # Exponencial
    "exp": exp,
    # Valor absoluto
    "abs": absval,
}


def execute(operation: str, *args: Any) -> Any:
    """Ejecuta una operación con los argumentos dados.

    Args:
        operation (str): El nombre de la operación a ejecutar.
        *args: Argumentos para la operación.

    Returns:
        Cualquier valor: El resultado de la operación.

    Raises:
        KeyError: Si el nombre de operación no está soportado.
    """
    if operation not in OPERATIONS:
        raise KeyError(f"Operación desconocida: {operation}")
    return OPERATIONS[operation](*args)