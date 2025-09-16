"""
Paquete de módulos para la calculadora científica.

Cada módulo define una función simple que implementa una operación
específica.  Estos módulos se importan desde el evaluador seguro
para que puedan utilizarse en expresiones arbitrarias introducidas
por el usuario.  Todas las funciones realizan validaciones básicas
de los argumentos y delegan la parte pesada a la biblioteca
estándar ``math`` cuando corresponde.
"""

from .addition import add
from .subtraction import subtract
from .multiplication import multiply
from .division import divide
from .power import power
from .sqrt import sqrt
from .cbrt import cbrt
from .root import root
from .log import log
from .ln import ln
from .factorial import factorial
from .trig import sin, cos, tan, asin, acos, atan
from .exp_func import exp
from .absval import absval
from .constants import pi, e

__all__ = [
    "add", "subtract", "multiply", "divide", "power",
    "sqrt", "cbrt", "root", "log", "ln", "factorial",
    "sin", "cos", "tan", "asin", "acos", "atan",
    "exp", "absval", "pi", "e",
]