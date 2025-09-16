"""
Interfaz gráfica para la calculadora científica.

Este módulo define la clase :class:`CalculatorApp` que construye
una interfaz de usuario utilizando Tkinter.  La calculadora
admite la introducción de expresiones matemáticas completas y
evalúa dichas expresiones mediante el evaluador seguro definido en
``evaluator.py``.  Dispone de botones para dígitos, operadores,
paréntesis y funciones científicas comunes, así como constantes
matemáticas.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox
from typing import Optional

from .evaluator import safe_eval


class CalculatorApp:
    """Aplicación de calculadora científica basada en Tkinter."""

    def __init__(self, master: Optional[tk.Tk] = None) -> None:
        self.master = master or tk.Tk()
        self.master.title("Calculadora Científica")
        self.master.resizable(False, False)
        # Campo de entrada donde el usuario escribe la expresión
        self.entry = tk.Entry(self.master, width=40, font=("Arial", 16))
        self.entry.grid(row=0, column=0, columnspan=6, padx=5, pady=5, sticky="we")
        # Variable para almacenar el último resultado (ans)
        self.last_result: Optional[float] = None
        # Construir botones
        self._create_buttons()

    def _create_buttons(self) -> None:
        """Crea y coloca todos los botones de la calculadora."""
        # Definir botones como (texto, comando)
        buttons = [
            # fila 1
            [
                ("7", lambda: self._append("7")),
                ("8", lambda: self._append("8")),
                ("9", lambda: self._append("9")),
                ("/", lambda: self._append("/")),
                ("sqrt", lambda: self._append("sqrt(")),
                ("cbrt", lambda: self._append("cbrt(")),
            ],
            # fila 2
            [
                ("4", lambda: self._append("4")),
                ("5", lambda: self._append("5")),
                ("6", lambda: self._append("6")),
                ("*", lambda: self._append("*")),
                ("^", lambda: self._append("^")),
                ("fact", lambda: self._append("factorial(")),
            ],
            # fila 3
            [
                ("1", lambda: self._append("1")),
                ("2", lambda: self._append("2")),
                ("3", lambda: self._append("3")),
                ("-", lambda: self._append("-")),
                ("log", lambda: self._append("log(")),
                ("ln", lambda: self._append("ln(")),
            ],
            # fila 4
            [
                ("0", lambda: self._append("0")),
                (".", lambda: self._append(".")),
                ("(", lambda: self._append("(")),
                (")", lambda: self._append(")")),
                ("+", lambda: self._append("+")),
                ("exp", lambda: self._append("exp(")),
            ],
            # fila 5
            [
                ("sin", lambda: self._append("sin(")),
                ("cos", lambda: self._append("cos(")),
                ("tan", lambda: self._append("tan(")),
                ("asin", lambda: self._append("asin(")),
                ("acos", lambda: self._append("acos(")),
                ("atan", lambda: self._append("atan(")),
            ],
            # fila 6
            [
                ("abs", lambda: self._append("abs(")),
                ("pi", lambda: self._append("pi")),
                ("e", lambda: self._append("e")),
                ("Ans", self._use_ans),
                ("C", self._clear),
                ("←", self._backspace),
            ],
            # fila 7
            [
                ("=", self._evaluate),
            ],
        ]
        # Posicionar botones en la cuadrícula
        row_index = 1
        for row in buttons:
            col_index = 0
            for (text, command) in row:
                # Botón de tamaño mayor para el igual
                if text == "=":
                    btn = tk.Button(self.master, text=text, width=40, height=2, font=("Arial", 14), command=command)
                    btn.grid(row=row_index, column=0, columnspan=6, padx=2, pady=2, sticky="we")
                else:
                    btn = tk.Button(self.master, text=text, width=6, height=2, font=("Arial", 12), command=command)
                    btn.grid(row=row_index, column=col_index, padx=2, pady=2)
                col_index += 1
            row_index += 1

    def _append(self, value: str) -> None:
        """Añade texto al campo de entrada."""
        self.entry.insert(tk.END, value)

    def _clear(self) -> None:
        """Limpia totalmente el campo de entrada."""
        self.entry.delete(0, tk.END)

    def _backspace(self) -> None:
        """Elimina el último carácter del campo de entrada."""
        current = self.entry.get()
        if current:
            self.entry.delete(len(current) - 1, tk.END)

    def _use_ans(self) -> None:
        """Inserta la última respuesta (ans) si existe."""
        if self.last_result is not None:
            self._append(str(self.last_result))

    def _evaluate(self) -> None:
        """Evalúa la expresión actual y muestra el resultado."""
        expr = self.entry.get()
        if not expr:
            return
        try:
            # Pasar la última respuesta como variable ``ans``
            vars_dict = {"ans": self.last_result} if self.last_result is not None else None
            result = safe_eval(expr, variables=vars_dict)
        except Exception as exc:
            messagebox.showerror("Error", f"Ocurrió un error al evaluar la expresión:\n{exc}")
            return
        # Mostrar el resultado en el campo de entrada y almacenar ans
        self.entry.delete(0, tk.END)
        self.entry.insert(0, str(result))
        self.last_result = result


def main() -> None:
    """Función principal para lanzar la aplicación."""
    app = CalculatorApp()
    app.master.mainloop()


if __name__ == "__main__":
    main()