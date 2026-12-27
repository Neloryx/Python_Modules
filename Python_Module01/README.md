*This project has been created as part of the 42 curriculum by thdeglos.*

# Code Cultivation — Python Module 01

## Description

**Code Cultivation** is a Python project from the 42 curriculum that introduces Object-Oriented Programming through a digital garden. It starts with the basic structure of a Python program, then builds a `Plant` class step by step: attributes and methods, constructors, encapsulation, inheritance, and finally analytics with nested, static and class members.

### Exercises

| Ex | Directory | File | What it does | Concept practiced |
|----|-----------|------|--------------|-------------------|
| 0 | `ex0/` | `ft_garden_intro.py` | Displays information about one plant | Shebang, `if __name__ == "__main__":`, variables |
| 1 | `ex1/` | `ft_garden_data.py` | Registers three plants | Classes, instances, attributes, `show()` |
| 2 | `ex2/` | `ft_plant_growth.py` | Simulates a week of growth | Methods that change the object's state, `round()` |
| 3 | `ex3/` | `ft_plant_factory.py` | Creates five plants ready to use | Constructor (`__init__`) |
| 4 | `ex4/` | `ft_garden_security.py` | Rejects negative heights and ages | Encapsulation, getters and setters, validation |
| 5 | `ex5/` | `ft_plant_types.py` | Adds `Flower`, `Tree` and `Vegetable` | Inheritance, `super()`, method overriding |
| 6 | `ex6/` | `ft_garden_analytics.py` | Adds `Seed` and usage statistics | Nested classes, `@staticmethod`, `@classmethod`, inheritance chain |

## Instructions

### Requirements

- Python 3.10 or later
- `flake8` (code style) and `mypy` (type checking)

No external package is needed to run the programs.

### Project structure

```
Python_Module01/
├── ex0/ft_garden_intro.py
├── ex1/ft_garden_data.py
├── ex2/ft_plant_growth.py
├── ex3/ft_plant_factory.py
├── ex4/ft_garden_security.py
├── ex5/ft_plant_types.py
└── ex6/ft_garden_analytics.py
```

### Running the programs

Each file is a standalone program. From the repository root:

```bash
python3 ex0/ft_garden_intro.py
python3 ex1/ft_garden_data.py
python3 ex2/ft_plant_growth.py
python3 ex3/ft_plant_factory.py
python3 ex4/ft_garden_security.py
python3 ex5/ft_plant_types.py
python3 ex6/ft_garden_analytics.py
```

The files start with `#!/usr/bin/env python3`, so they can also be run directly once made executable:

```bash
chmod +x ex0/ft_garden_intro.py
./ex0/ft_garden_intro.py
```

### Checks

```bash
flake8 ex*/
for file in ex*/*.py; do mypy "$file"; done
```

`mypy` is run file by file because each exercise defines its own `Plant` class.

## Key concepts

- **`if __name__ == "__main__":`** — the block runs when the file is executed, but not when it is imported.
- **Class and instance** — `Plant` is the model; each plant created from it has its own data.
- **Encapsulation** — a leading underscore (`_height`) marks an attribute as protected. It is a convention, so data is changed through `set_height()` and `set_age()`, which validate it.
- **Inheritance** — specialized types reuse the `Plant` code and call it with `super()` before adding their own behavior.
- **Static and class methods** — `is_older_than_year()` needs no instance; `anonymous()` receives the class and builds a default plant.
- **Nested class** — `_Stats` counts the calls made on a plant; `Tree` extends it to also count `produce_shade()`.

## Resources

- [Python tutorial — Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python documentation — `__main__`](https://docs.python.org/3/library/__main__.html)
- [Python documentation — `super()`](https://docs.python.org/3/library/functions.html#super)
- [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 484 — Type Hints](https://peps.python.org/pep-0484/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
