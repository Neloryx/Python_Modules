*This project has been created as part of the 42 curriculum by thdeglos.*

# The Codex — Packages, Environments and the Alchemist's Toolchain

## Description

**The Codex** is a Python project from the 42 curriculum, set in an alchemist's laboratory. It covers two sides of a real Python project: preparing a reproducible and secure working environment (virtual environments, dependencies, configuration), then organizing code into a package (`__init__.py`, absolute and relative imports, circular dependencies).

### Exercises

| Ex | Name | Files | Concept practiced |
|----|------|-------|-------------------|
| 0 | The Sealed Laboratory | `ex0/` | Virtual environments, pip, Poetry |
| 1 | The Oracle | `ex1/` | Environment variables, `.env` files, secrets |
| 2 | The Alembic | `elements.py`, `alchemy/`, `ft_alembic_*.py` | Modules, packages, package interface |
| 3 | Distillation and Transmutation | `alchemy/potions.py`, `alchemy/transmutation/`, `ft_distillation_0.py`, `ft_transmutation_0.py` | Subpackages, absolute and relative imports |
| 4 | Avoid the Explosion | `alchemy/grimoire/`, `ft_kaboom_*.py` | Circular dependencies |

Exercises 0 and 1 are self-contained. Exercises 2 to 4 build one package tree, each adding to the previous one.

### Project structure

```
.
├── ex0/
│   ├── construct.py
│   ├── loading.py
│   ├── pyproject.toml
│   └── requirements.txt
├── ex1/
│   ├── .env.example
│   ├── .gitignore
│   ├── oracle.py
│   └── requirements.txt
├── alchemy/
│   ├── __init__.py
│   ├── elements.py
│   ├── potions.py
│   ├── transmutation/
│   │   ├── __init__.py
│   │   └── recipes.py
│   └── grimoire/
│       ├── __init__.py
│       ├── dark_spellbook.py
│       ├── dark_validator.py
│       ├── light_spellbook.py
│       └── light_validator.py
├── elements.py
├── ft_alembic_0.py
├── ft_alembic_1.py
├── ft_distillation_0.py
├── ft_transmutation_0.py
├── ft_kaboom_0.py
└── ft_kaboom_1.py
```

## Instructions

### Requirements

- Python 3.10 or later
- `pip` and the `venv` module
- Poetry (exercise 0 only)
- `flake8` and `mypy` for the checks

Unless stated otherwise, commands are run from the repository root.

### Setting up a virtual environment

```bash
python3 -m venv lab_env
source lab_env/bin/activate      # On Windows: lab_env\Scripts\activate
```

Run `deactivate` to leave it. The virtual environment is not part of the repository.

### Exercise 0 — The Sealed Laboratory

`construct.py` reports whether it runs inside a virtual environment and where packages are installed. Run it once outside and once inside one to compare:

```bash
python3 ex0/construct.py
```

`loading.py` imports `pandas` and `numpy`, displays their versions, and prints installation instructions if one is missing.

With pip:

```bash
pip install -r ex0/requirements.txt
python3 ex0/loading.py
```

With Poetry:

```bash
cd ex0
poetry install
poetry run python loading.py
```

### Exercise 1 — The Oracle

`oracle.py` builds its configuration from environment variables, with an optional `ex1/.env` file for development.

```bash
pip install -r ex1/requirements.txt
python3 ex1/oracle.py                     # without configuration
cp ex1/.env.example ex1/.env              # then edit ex1/.env
python3 ex1/oracle.py                     # with the .env file
MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
```

A variable already set in the environment takes priority over the `.env` file.

| Variable | Role | If missing |
|----------|------|------------|
| `MATRIX_MODE` | `development` or `production` | `development` |
| `DATABASE_URL` | Data storage connection string | Local instance in development, reported missing in production |
| `API_KEY` | Secret key for external services | Reported missing |
| `LOG_LEVEL` | Logging verbosity | `DEBUG` in development, `ERROR` in production |
| `ZION_ENDPOINT` | URL of the remote network | Network reported offline |

The `.env` file is listed in `ex1/.gitignore` and must never be committed.

### Exercises 2 to 4 — The package

| Script | What it shows | Expected result |
|--------|---------------|-----------------|
| `python3 ft_alembic_0.py` | `import elements` | Creates fire |
| `python3 ft_alembic_1.py` | `import alchemy` | Creates air, then raises `AttributeError` on `create_earth` |
| `python3 ft_distillation_0.py` | `from ... import ...` | Brews two potions |
| `python3 ft_transmutation_0.py` | `import alchemy.transmutation.recipes` | Turns lead into gold |
| `python3 ft_kaboom_0.py` | Circular dependency handled | Records a light spell |
| `python3 ft_kaboom_1.py` | Circular dependency left broken | Raises `ImportError` |

The errors raised by `ft_alembic_1.py` and `ft_kaboom_1.py` are **intentional**.

### Checks

```bash
flake8 elements.py alchemy ex0 ex1 ft_*.py
mypy elements.py alchemy ft_*.py ex0/*.py ex1/oracle.py
```

`mypy` reports one expected error, on `alchemy.create_earth()` in `ft_alembic_1.py`.

## Key concepts

### Virtual environments

A virtual environment has its own `site-packages` folder, so packages installed in it do not affect the system or other projects. It does **not** isolate the operating system, files, network or environment variables: it is not a sandbox. Inside one, `sys.prefix` differs from `sys.base_prefix`, which is how `construct.py` detects it.

### pip and Poetry

`requirements.txt` lists the packages and version constraints that pip resolves at install time. `pyproject.toml` describes the project and its constraints; Poetry also writes the exact resolved versions to `poetry.lock`, which makes installs reproducible when that file is shared.

### Secrets and configuration

A secret written in the source code ends up in the Git history. An environment variable keeps it outside the code and lets each machine use its own value. It is still not perfectly safe: it is stored in plain text, inherited by child processes, and can leak through logs or a committed `.env` file.

### Packages and `__init__.py`

`alchemy/__init__.py` imports only `create_air`, so only that function is an attribute of the `alchemy` package. `create_earth` is not private: it stays reachable through `alchemy.elements.create_earth()`.

### Absolute and relative imports

- **Absolute** (`from alchemy.elements import create_air`) gives the full path from the project root. It is explicit and easy to follow.
- **Relative** (`from ..potions import strength_potion`) starts from the current package. It survives a renaming of the package, but only works inside a package.

### Circular dependencies

Two modules that import each other at the top of the file fail: when the second one asks for a name, the first one is only partially loaded and has not defined it yet. This is what happens with the dark grimoire.

The light grimoire imports the spellbook **inside** `validate_ingredients()`. The import then runs when the function is called, after both modules are fully loaded. Other solutions are to pass the allowed ingredients as an argument, or to move them to a third module.

## Resources

- [Python documentation — `venv`](https://docs.python.org/3/library/venv.html)
- [Python tutorial — Modules and packages](https://docs.python.org/3/tutorial/modules.html)
- [Python documentation — The import system](https://docs.python.org/3/reference/import.html)
- [pip — Requirements file format](https://pip.pypa.io/en/stable/reference/requirements-file-format/)
- [Poetry documentation](https://python-poetry.org/docs/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
