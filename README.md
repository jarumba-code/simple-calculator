# Simple Calculator

A small interactive command-line calculator written in Python. It supports addition, subtraction, multiplication and division, with input validation and a clear division-by-zero error.

## Requirements

- Python 3.9 or newer
- No third-party packages

## Run

From the repository directory:

```bash
python "SIMPLE CALCULATOR.py"
```

The menu accepts:

| Choice | Operation |
|---|---|
| 1 | Addition |
| 2 | Subtraction |
| 3 | Multiplication |
| 4 | Division |
| 5 | Exit |

The program keeps running until the user selects Exit. Invalid menu entries and non-numeric values are handled without recursively restarting the program.

## Use the arithmetic function

The `calculate(choice, first, second)` function can also be imported by another Python module:

```python
from importlib.machinery import SourceFileLoader

calculator = SourceFileLoader("calculator", "SIMPLE CALCULATOR.py").load_module()
print(calculator.calculate("1", 12, 5))  # 17
```

## Tests

Run the standard-library unit tests:

```bash
python -m unittest discover -s tests -v
```

## Scope

This is a beginner-friendly command-line project, not a scientific calculator. It does not currently implement expression parsing, operator precedence, memory functions or a graphical interface.
