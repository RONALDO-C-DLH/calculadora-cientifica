"""
Paquete principal de la calculadora científica.

Al importar ``scientific_calculator`` se expone la función
:func:`~scientific_calculator.evaluator.safe_eval` para evaluar
expresiones seguras y, de manera indirecta, los módulos de
operaciones disponibles en :mod:`scientific_calculator.modules`.
"""

from .evaluator import safe_eval  # noqa: F401

__all__ = ["safe_eval"]