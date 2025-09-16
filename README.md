# Calculadora Científica

Este proyecto implementa una **calculadora científica modular** en
Python.  La calculadora se organiza en un paquete de módulos que
implementan operaciones matemáticas básicas y avanzadas y una
interfaz gráfica construida con Tkinter que permite al usuario
introducir y evaluar expresiones completas.

## Características

* **Arquitectura modular:** cada operación está implementada en
  un módulo independiente dentro del paquete `modules`.  Esto
  facilita la extensión y la reutilización de funciones.
* **Evaluación segura de expresiones:** se utiliza un evaluador
  propio (`evaluator.py`) basado en el módulo `ast` de Python,
  evitando el uso de `eval` y limitando la sintaxis a un
  subconjunto seguro.  Se admiten operaciones de suma, resta,
  multiplicación, división, módulo, potencias, raíces, logaritmos,
  factoriales, funciones trigonométricas (directas e inversas),
  exponencial y valor absoluto.  También se proporcionan las
  constantes `pi` y `e`, así como la variable `ans` que almacena
  el último resultado.
* **Interfaz gráfica intuitiva:** la GUI permite escribir
  expresiones de forma libre y dispone de botones para los
  operadores y funciones más utilizados.  El resultado se muestra
  en el mismo campo de entrada y se almacena para uso posterior.

## Estructura del proyecto

```
scientific_calculator/
│
├── modules/           # Conjunto de funciones matemáticas
│   ├── __init__.py    # Importa y expone todas las funciones
│   ├── addition.py    # Suma
│   ├── subtraction.py # Resta
│   ├── multiplication.py # Multiplicación
│   ├── division.py    # División (con validación)
│   ├── power.py       # Potencia
│   ├── sqrt.py        # Raíz cuadrada
│   ├── cbrt.py        # Raíz cúbica (real)
│   ├── root.py        # Raíz n‑ésima (real)
│   ├── log.py         # Logaritmo en base arbitraria
│   ├── ln.py          # Logaritmo natural
│   ├── factorial.py   # Factorial de enteros no negativos
│   ├── trig.py        # Funciones trigonométricas (sin, cos, tan, etc.)
│   ├── exp_func.py    # Exponencial
│   ├── absval.py      # Valor absoluto
│   └── constants.py   # Constantes pi y e
│
├── evaluator.py       # Evaluador de expresiones seguro
├── controller.py      # Mapeo de operaciones (útil para futuras extensiones)
├── gui.py             # Interfaz gráfica (Tkinter)
├── main.py            # Entrada principal del programa
└── README.md          # Este documento
```

## Requisitos

El proyecto está pensado para funcionar con **Python 3.9** o
posterior, ya que utiliza `ast` y anotaciones de tipo.  No se
requieren dependencias externas aparte de la biblioteca estándar.

## Uso

1. Asegúrate de tener Python 3 instalado en tu sistema.
2. Ejecuta la calculadora con:

   ```bash
   python -m scientific_calculator
   ```

   También puedes ejecutar directamente `main.py` si estás dentro del
   directorio `scientific_calculator`:

   ```bash
   python main.py
   ```

3. Escribe la expresión en el campo de texto o utiliza los botones
   para introducirla.  Pulsa `=` para evaluar.  Si ocurre algún
   error (división por cero, argumentos fuera de dominio,
   sintaxis incorrecta…), se mostrará un mensaje explicativo.

4. Utiliza `Ans` para insertar el último resultado en una nueva
   expresión.

## Extensión

La arquitectura modular y el evaluador seguro facilitan la adición de
nuevas funciones.  Para añadir una operación:

1. Crea un nuevo módulo en `modules/` con la función deseada y
   asegúrate de importarla en `modules/__init__.py`.
2. Registra la función en el diccionario `_env` de `evaluator.py` para
   que esté disponible en las expresiones, y añade sinónimos si
   procede.
3. (Opcional) Registra el nombre en `controller.py` si quieres
   habilitar llamadas explícitas fuera del evaluador.
4. Añade un botón en `gui.py` si quieres que pueda añadirse fácilmente
   desde la interfaz gráfica.

Con esta estructura es sencillo ampliar la funcionalidad sin poner en
riesgo la seguridad ni romper la interfaz existente.