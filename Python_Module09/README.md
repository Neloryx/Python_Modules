*This project has been created as part of the 42 curriculum by thdeglos.*

# Cosmic Data — Python Module 09

## Description

**Cosmic Data** is a Python project from the 42 curriculum about data validation with **Pydantic v2**. Through three space-themed scenarios (station monitoring, alien contact reports and crew management), it goes from simple field constraints to custom business rules and nested models.

### Exercises

| Ex | Directory | File | Models | Concept practiced |
|----|-----------|------|--------|-------------------|
| 0 | `ex0/` | `space_station.py` | `SpaceStation` | `BaseModel`, `Field` constraints |
| 1 | `ex1/` | `alien_contact.py` | `ContactType`, `AlienContact` | Enums, `@model_validator` |
| 2 | `ex2/` | `space_crew.py` | `Rank`, `CrewMember`, `SpaceMission` | Nested models, rules across a list |

Each program shows a valid instance, then an invalid one with its error message.

## Instructions

### Requirements

- Python 3.10 or later
- Pydantic 2.x, installed with `pip` in a virtual environment
- `flake8` (code style) and `mypy` (type checking)

### Installation

From the repository root:

```bash
python3 -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
pip install "pydantic>=2,<3" flake8 mypy
```

The virtual environment is not part of the repository.

### Running the programs

```bash
python3 ex0/space_station.py
python3 ex1/alien_contact.py
python3 ex2/space_crew.py
```

### Checks

```bash
flake8 ex*/
for file in ex*/*.py; do mypy "$file"; done
```

## Validation rules

### Alien contact (exercise 1)

- The contact ID must start with `AC`.
- A physical contact must be verified.
- A telepathic contact needs at least 3 witnesses.
- A strong signal (above 7.0) needs a received message.

### Space mission (exercise 2)

- The mission ID must start with `M`.
- The crew needs at least one commander or captain.
- A mission longer than 365 days needs at least 50% of experienced crew (5 years or more).
- All crew members must be active.

## Key concepts

- **`BaseModel`** — data is validated when the object is created; invalid data raises a `ValidationError`.
- **`Field`** — declares constraints such as `min_length`, `max_length`, `ge` (greater or equal) and `le` (less or equal).
- **Type conversion** — by default, Pydantic converts compatible values: the string `"2026-12-01T10:30:00"` is accepted for a `datetime` field.
- **`@model_validator(mode="after")`** — runs once all fields are valid, so a rule can compare several of them. It must return `self`.
- **Nested models** — each `CrewMember` of a mission is validated too, and the error indicates its position in the crew.

## Resources

- [Pydantic documentation — Models](https://docs.pydantic.dev/latest/concepts/models/)
- [Pydantic documentation — Fields](https://docs.pydantic.dev/latest/concepts/fields/)
- [Pydantic documentation — Validators](https://docs.pydantic.dev/latest/concepts/validators/)
- [Python documentation — `enum`](https://docs.python.org/3/library/enum.html)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
