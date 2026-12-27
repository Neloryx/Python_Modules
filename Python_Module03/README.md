*This project has been created as part of the 42 curriculum by thdeglos.*

# Data Quest — Python Module 03

## Description

**Data Quest** is a Python project from the 42 curriculum about collections and data processing. Through a game data scenario (scores, positions, achievements, inventory, events), it practices command-line arguments, lists, tuples, sets, dictionaries, generators and comprehensions.

### Exercises

| Ex | Directory | File | What it does | Concept practiced |
|----|-----------|------|--------------|-------------------|
| 0 | `ex0/` | `ft_command_quest.py` | Displays the program name and its arguments | `sys.argv` |
| 1 | `ex1/` | `ft_score_analytics.py` | Computes statistics on player scores | Lists, `sum()`, `min()`, `max()` |
| 2 | `ex2/` | `ft_coordinate_system.py` | Reads 3D positions and computes distances | Tuples, unpacking, `input()`, `math.sqrt()` |
| 3 | `ex3/` | `ft_achievement_tracker.py` | Compares the achievements of four players | Sets: union, intersection, difference |
| 4 | `ex4/` | `ft_inventory_system.py` | Builds and analyzes an inventory | Dictionaries |
| 5 | `ex5/` | `ft_data_stream.py` | Generates and consumes game events | Generators, `yield`, `next()` |
| 6 | `ex6/` | `ft_data_alchemist.py` | Transforms player names and scores | List and dict comprehensions |

## Instructions

### Requirements

- Python 3.10 or later
- `flake8` (code style) and `mypy` (type checking)

Only the standard library is used (`sys`, `math`, `random`, `typing`).

### Project structure

```
Python_Module03/
├── ex0/ft_command_quest.py
├── ex1/ft_score_analytics.py
├── ex2/ft_coordinate_system.py
├── ex3/ft_achievement_tracker.py
├── ex4/ft_inventory_system.py
├── ex5/ft_data_stream.py
└── ex6/ft_data_alchemist.py
```

### Running the programs

From the repository root:

```bash
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py 1500 2300 1800
python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

- **Exercise 2** is interactive: enter two positions in the format `x,y,z`, for example `1,2,3`.
- **Exercise 4** expects arguments in the format `name:quantity`. Invalid and duplicate items are reported and ignored.
- **Exercises 3, 5 and 6** use random data, so the output changes on each run.

### Checks

```bash
flake8 ex*/
for file in ex*/*.py; do mypy "$file"; done
```

## Key concepts

- **List** — an ordered and mutable collection, used to store the scores.
- **Tuple** — an ordered but immutable collection, suited to a position `(x, y, z)`.
- **Set** — an unordered collection of unique values, ideal to compare achievements.
- **Dictionary** — associates a key with a value, such as an item name with its quantity.
- **Generator** — produces values one at a time with `yield`, only when requested, without building the whole sequence in memory.
- **Comprehension** — a compact way to build a list or a dictionary from another collection, with an optional filter.

## Resources

- [Python tutorial — Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python tutorial — Generators](https://docs.python.org/3/tutorial/classes.html#generators)
- [Python documentation — `sys.argv`](https://docs.python.org/3/library/sys.html#sys.argv)
- [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
