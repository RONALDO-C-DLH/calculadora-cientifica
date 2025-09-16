"""
Punto de entrada de la calculadora científica.

Permite ejecución como paquete (python -m scientific_calculator)
y también como script directo (python main.py).
"""

# Soporta ambos contextos de importación
try:
    # Cuando se ejecuta como paquete
    from .gui import main as _start_gui
except ImportError:
    # Cuando se ejecuta el archivo directamente dentro de la carpeta
    from gui import main as _start_gui  # type: ignore


def main() -> None:
    _start_gui()


if __name__ == "__main__":
    main()
