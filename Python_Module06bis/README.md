*This project has been created as part of the 42 curriculum by thdeglos.*

# Code Nexus — Abstract Architecture, from Data Streams to Battle Strategies

## Description

**Code Nexus** is a Python project from the 42 curriculum about abstract classes, method overriding and subtype polymorphism. It has two parts. The first builds a data processing pipeline with a plugin system. The second builds a creature combat sandbox to practice design patterns: abstract factory, capabilities and interchangeable strategies.

### Exercises

| Ex | Name | Files | Concept practiced |
|----|------|-------|-------------------|
| 0 | Data Processor | `data_processor.py` | Abstract base classes, method overriding |
| 1 | Data Stream | `data_stream.py` | Subtype polymorphism |
| 2 | Data Pipeline | `data_pipeline.py` | `Protocol`, duck typing, plugins |
| 3 | Entity Factories and Capabilities | `ex3/`, `battle.py`, `capacitor.py` | Abstract factory, multiple inheritance |
| 4 | Abstract Strategy | `ex4/`, `tournament.py` | Strategy pattern, custom exception |

### Project structure

```
.
├── data_processor.py
├── data_stream.py
├── data_pipeline.py
├── ex3/
│   ├── __init__.py
│   ├── capability.py
│   ├── creature.py
│   ├── factory.py
│   ├── flame.py
│   └── shifter.py
├── ex4/
│   ├── __init__.py
│   └── strategy.py
├── battle.py
├── capacitor.py
└── tournament.py
```

## Instructions

### Requirements

- Python 3.10 or later
- `flake8` (code style) and `mypy` (type checking)

Only `abc` and `typing` are imported from the standard library. No external package is needed.

### Running the programs

From the repository root:

```bash
python3 data_processor.py
python3 data_stream.py
python3 data_pipeline.py
python3 battle.py
python3 capacitor.py
python3 tournament.py
```

### Checks

```bash
flake8 .
mypy .
```

`mypy` reports one error in `data_processor.py`, where a string is passed to `NumericProcessor.ingest()`. It is **intentional**: the subject asks to test invalid input without prior validation.

## Part 1 — Data pipeline

### Processors

`DataProcessor` is an abstract class. Each subclass implements `validate()` and `ingest()`, while `output()` is shared.

| Processor | Accepts | Stored as |
|-----------|---------|-----------|
| `NumericProcessor` | `int`, `float`, or a list of them (`bool` is rejected) | One string per number |
| `TextProcessor` | `str` or a list of strings | One entry per string |
| `LogProcessor` | A dictionary of strings with `log_level` and `log_message`, or a list of them | `LEVEL: message` |

`output()` returns the oldest entry with its rank and removes it (first in, first out). `ingest()` raises a `ValueError` on invalid data.

### Stream and export

`DataStream` gives each element to the first registered processor that accepts it, and reports the elements nobody can handle. In `data_pipeline.py`, `output_pipeline()` takes up to `nb` entries from each processor and sends them to a plugin:

- `CSVExportPlugin` writes one comma-separated line and quotes values when needed.
- `JSONExportPlugin` builds a JSON object with `item_<rank>` keys and escapes special characters.

## Part 2 — Combat sandbox

### Creatures and factories

| Factory | Base | Evolved |
|---------|------|---------|
| `FlameFactory` | `Flameling` (Fire) | `Pyrodon` (Fire/Flying) |
| `TransformCreatureFactory` | `Shiftling` (Normal) | `Morphagon` (Normal/Dragon) |

The `ex3` package exposes only the factories, so creatures are created through them.

### Strategies

| Strategy | Valid for | Action |
|----------|-----------|--------|
| `NormalStrategy` | Any creature | `attack()` |
| `AggressiveStrategy` | Creatures with `TransformCapability` | `transform()`, `attack()`, `revert()` |

`tournament.py` makes each opponent face every other one once. An invalid creature and strategy pair raises `InvalidStrategyError`, which aborts the tournament.

## Key concepts

- **Abstract base class** — cannot be instantiated; a subclass must implement every abstract method before it can be.
- **Polymorphism** — `DataStream` calls `validate()` and `ingest()` without knowing which processor it is using. Adding a data type only requires a new class.
- **ABC vs Protocol** — an ABC requires explicit inheritance. A `Protocol` only requires matching methods, checked by `mypy`, so a plugin needs no link to the pipeline.
- **Abstract factory** — the calling code asks for a base or evolved creature without naming its class.
- **Capability** — `TransformCapability` does not inherit from `Creature`, so only the creatures that can transform have `transform()` and `revert()`.
- **Strategy** — the decision of how to fight is moved out of the tournament. Strategies check capabilities with `isinstance`, never the creature family.

## Resources

- [Python documentation — `abc`](https://docs.python.org/3/library/abc.html)
- [Python documentation — `typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)
- [PEP 544 — Protocols: structural subtyping](https://peps.python.org/pep-0544/)
- [Refactoring Guru — Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory)
- [Refactoring Guru — Strategy](https://refactoring.guru/design-patterns/strategy)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
