"""
Evaluador seguro de expresiones para la calculadora científica.

Este módulo proporciona la función :func:`safe_eval` que toma una
cadena de texto con una expresión aritmética y la evalúa en un
entorno controlado.  A diferencia de ``eval`` de Python, este
evaluador solo admite un subconjunto seguro del lenguaje:

* Números decimales con separador ``.``.
* Operadores aritméticos básicos: suma (``+``), resta (``-``),
  multiplicación (``*``), división (``/``), módulo (``%``) y
  exponenciación (``**``).  El símbolo ``^`` se convierte en
  ``**`` de forma automática para mayor comodidad.
* Paréntesis para agrupar.
* Llamadas a funciones predefinidas (``sin``, ``cos``, ``tan``,
  ``asin``, ``acos``, ``atan``, ``sqrt``, ``cbrt``, ``root``,
  ``log``, ``ln``, ``factorial``, ``exp``, ``abs``) y sus
  sinónimos.
* Constantes ``pi`` y ``e``.

Se utiliza la librería ``ast`` para construir un árbol abstracto
de la expresión y recorrerlo de forma segura.  Cualquier nodo
desconocido resultará en una excepción y, por lo tanto, se evita
la ejecución de código arbitrario.
"""

from __future__ import annotations

import ast
import operator as op
from typing import Any, Callable, Dict, Optional

# Importamos las funciones y constantes directamente desde el
# subpaquete ``modules``.  Cada módulo define una función
# independiente y ``modules/__init__.py`` las reexporta.  Al
# importar desde ``.modules`` evitamos depender de símbolos en
# ``scientific_calculator/__init__.py``, que podría no exponerlos.
from .modules import (
    add, subtract, multiply, divide, power,
    sqrt, cbrt, root, log, ln, factorial,
    sin, cos, tan, asin, acos, atan, exp,
    absval, pi, e,
)


class SafeEvaluator:
    """Clase que implementa un evaluador seguro para expresiones matemáticas.

    Instanciar esta clase crea un contexto de funciones y constantes
    disponibles.  Utilice el método :meth:`evaluate` para evaluar
    expresiones.  Se puede reutilizar la misma instancia para
    evaluar múltiples expresiones.
    """

    def __init__(self) -> None:
        # Mapeo de operadores binarios a funciones
        self._bin_ops: Dict[type, Callable[[Any, Any], Any]] = {
            ast.Add: add,
            ast.Sub: subtract,
            ast.Mult: multiply,
            ast.Div: divide,
            ast.Mod: op.mod,
            ast.Pow: power,
        }
        # Mapeo de operadores unarios a funciones
        self._unary_ops: Dict[type, Callable[[Any], Any]] = {
            ast.UAdd: lambda x: x,
            ast.USub: lambda x: -x,
        }
        # Tabla de símbolos: funciones y constantes disponibles
        self._env: Dict[str, Any] = {
            # funciones aritméticas básicas
            "add": add,
            "subtract": subtract,
            "multiply": multiply,
            "divide": divide,
            "power": power,
            "pow": power,
            # raíces
            "sqrt": sqrt,
            "cbrt": cbrt,
            "root": root,
            # logaritmos
            "log": log,
            "ln": ln,
            # factorial
            "factorial": factorial,
            "fact": factorial,
            # trigonometría directa
            "sin": sin,
            "cos": cos,
            "tan": tan,
            # trigonometría inversa
            "asin": asin,
            "arcsin": asin,
            "acos": acos,
            "arccos": acos,
            "atan": atan,
            "arctan": atan,
            # exponencial
            "exp": exp,
            # valor absoluto
            "abs": absval,
            "absval": absval,
            # constantes matemáticas
            "pi": pi,
            "e": e,
        }

    def evaluate(self, expr: str, variables: Optional[Dict[str, Any]] = None) -> Any:
        """Evalúa de forma segura una expresión matemática.

        La expresión puede contener números, operadores, paréntesis,
        funciones predefinidas y constantes.  Opcionalmente, se
        pueden pasar variables adicionales mediante el parámetro
        ``variables``, que se incorporan al entorno de evaluación.

        Args:
            expr (str): La expresión a evaluar.
            variables (dict, optional): Un mapeo de nombres a valores
                que el evaluador utilizará al resolver nombres.

        Returns:
            Cualquier tipo numérico: El resultado de la expresión.

        Raises:
            Exception: Cualquier excepción asociada a la sintaxis o a
                operaciones inválidas (por ejemplo, división por cero,
                logaritmo de números no permitidos, etc.).
        """
        if not isinstance(expr, str):
            raise TypeError("La expresión debe ser una cadena de caracteres")
        # Sustituir ciertos símbolos por representaciones válidas
        normalized = expr
        # Reemplazar ^ por ** para potencias
        normalized = normalized.replace("^", "**")
        # NO reemplazamos las comas globalmente, ya que en el contexto de
        # funciones actúan como separadores de argumentos.  Se asume
        # que el separador decimal es el punto.
        # Reemplazar símbolo de raíz cuadrada unicode si el usuario lo usa
        normalized = normalized.replace("√", "sqrt")
        # Reemplazar π por pi
        normalized = normalized.replace("π", "pi")
        # Eliminar espacios en blanco innecesarios
        normalized = normalized.strip()
        # Analizar la expresión con ast
        try:
            tree = ast.parse(normalized, mode="eval")
        except SyntaxError as exc:
            raise SyntaxError(f"Error de sintaxis en la expresión: {exc.msg}") from None
        # Preparar entorno
        env: Dict[str, Any] = dict(self._env)
        if variables:
            env.update(variables)
        # Evaluar el nodo
        return self._eval_node(tree.body, env)

    def _eval_node(self, node: ast.AST, env: Dict[str, Any]) -> Any:
        """Evalúa recursivamente un nodo del AST en el entorno dado."""
        if isinstance(node, ast.Num):  # números para versiones antiguas de Python
            return node.n
        if isinstance(node, ast.Constant):  # números y constantes para Python >=3.8
            # No permitimos strings ni otros tipos
            if isinstance(node.value, (int, float)):
                return node.value
            else:
                raise TypeError(f"Tipo de literal no soportado: {type(node.value).__name__}")
        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type not in self._bin_ops:
                raise TypeError(f"Operador binario no soportado: {op_type.__name__}")
            left = self._eval_node(node.left, env)
            right = self._eval_node(node.right, env)
            return self._bin_ops[op_type](left, right)
        if isinstance(node, ast.UnaryOp):
            op_type = type(node.op)
            if op_type not in self._unary_ops:
                raise TypeError(f"Operador unario no soportado: {op_type.__name__}")
            operand = self._eval_node(node.operand, env)
            return self._unary_ops[op_type](operand)
        if isinstance(node, ast.Call):
            # Solo se permiten llamadas a funciones definidas en env
            # AST asegura que node.func es un objeto
            func_node = node.func
            if isinstance(func_node, ast.Name):
                func_name = func_node.id
            else:
                raise TypeError("Solo se permiten llamadas a funciones por nombre simple")
            if func_name not in env:
                raise NameError(f"Nombre de función desconocido: {func_name}")
            func = env[func_name]
            # Evaluar argumentos
            args = [self._eval_node(arg, env) for arg in node.args]
            # Evaluar argumentos nombrados (no soportado)
            if node.keywords:
                # Python permite **kwargs, pero aquí lo prohibimos por seguridad
                raise TypeError("No se permiten argumentos con nombre en funciones")
            return func(*args)
        if isinstance(node, ast.Name):
            # Comprobar que el nombre está permitido en el entorno
            if node.id not in env:
                raise NameError(f"Nombre desconocido: {node.id}")
            return env[node.id]
        if isinstance(node, ast.Expr):
            return self._eval_node(node.value, env)
        # Para cualquier otro tipo de nodo, no lo permitimos
        raise TypeError(f"Expresión no permitida: {type(node).__name__}")


def safe_eval(expr: str, variables: Optional[Dict[str, Any]] = None) -> Any:
    """Función auxiliar que evalúa una expresión utilizando una instancia compartida del evaluador.

    Esta función crea una instancia de :class:`SafeEvaluator` en la
    primera llamada y la reutiliza en las siguientes.  Está pensada
    para un uso rápido desde otros módulos, por ejemplo la interfaz
    gráfica.
    """
    # Crear una instancia estática (singleton) utilizando el atributo
    # de función.  Python garantiza que los atributos definidos en
    # funciones son persistentes.
    if not hasattr(safe_eval, "_evaluator"):
        safe_eval._evaluator = SafeEvaluator()  # type: ignore[attr-defined]
    return safe_eval._evaluator.evaluate(expr, variables)