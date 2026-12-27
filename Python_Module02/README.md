*This project has been created as part of the 42 curriculum by thdeglos.*

# Garden Guardian — Python Module 02

## Description

**Garden Guardian** is a Python project from the 42 curriculum about error handling. Through a smart garden scenario (temperature sensors, plants, watering system), it shows how to catch, raise and create exceptions so that a program keeps running, or stops cleanly, when something goes wrong.

### Exercises

| Ex | Directory | File | What it does | Concept practiced |
|----|-----------|------|--------------|-------------------|
| 0 | `ex0/` | `ft_first_exception.py` | Converts a sensor reading to an integer | `try` / `except`, `ValueError` |
| 1 | `ex1/` | `ft_raise_exception.py` | Rejects temperatures outside 0–40°C | `raise` |
| 2 | `ex2/` | `ft_different_errors.py` | Triggers and catches four error types | Built-in exceptions, catching several types at once |
| 3 | `ex3/` | `ft_custom_errors.py` | Defines `GardenError`, `PlantError`, `WaterError` | Custom exceptions, inheritance |
| 4 | `ex4/` | `ft_finally_block.py` | Always closes the watering system | `finally` |

## Instructions

### Requirements

- Python 3.10 or later
- `flake8` (code style) and `mypy` (type checking)

No external package is needed to run the programs.

### Project structure

```
Python_Module02/
├── ex0/ft_first_exception.py
├── ex1/ft_raise_exception.py
├── ex2/ft_different_errors.py
├── ex3/ft_custom_errors.py
└── ex4/ft_finally_block.py
```

### Running the programs

Each file is a standalone program. From the repository root:

```bash
python3 ex0/ft_first_exception.py
python3 ex1/ft_raise_exception.py
python3 ex2/ft_different_errors.py
python3 ex3/ft_custom_errors.py
python3 ex4/ft_finally_block.py
```

### Checks

```bash
flake8 ex*/
for file in ex*/*.py; do mypy "$file"; done
```

`mypy` reports one error in `ex2/ft_different_errors.py` (`"abc" + 1`). It is **intentional**: the subject requires faulty code that raises a `TypeError`.

## Key concepts

- **`try` / `except`** — the risky code goes in `try`; if it raises a matching exception, `except` handles it and the program continues.
- **`raise`** — signals an error when a value is technically valid but not acceptable, such as 100°C for a plant.
- **Several types at once** — `except (ValueError, TypeError) as e:` handles any exception listed in the tuple.
- **Exception hierarchy** — `PlantError` and `WaterError` inherit from `GardenError`, so `except GardenError` catches both.
- **`finally`** — runs whether an error occurred or not, even when `except` executes a `return`. It is used to release resources.

## Resources

- [Python tutorial — Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python documentation — Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)
- [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
