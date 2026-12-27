*This project has been created as part of the 42 curriculum by thdeglos.*

# Data Archivist — Python Module 04

## Description

**Data Archivist** is a Python project from the 42 curriculum about file operations. Set in the "Cyber Archives" of 2087, it covers reading and writing files, the three standard streams, error handling and context managers.

### Exercises

| Ex | Directory | File | What it does | Concept practiced |
|----|-----------|------|--------------|-------------------|
| 0 | `ex0/` | `ft_ancient_text.py` | Displays the content of a file, like `cat` | `open()`, `read()`, `close()`, `sys.argv` |
| 1 | `ex1/` | `ft_archive_creation.py` | Adds `#` to each line and saves the result | Write mode, `write()` |
| 2 | `ex2/` | `ft_stream_management.py` | Same program, using the standard streams | `sys.stdin`, `sys.stdout`, `sys.stderr`, `flush()` |
| 3 | `ex3/` | `ft_vault_security.py` | Reads or writes a file through `secure_archive()` | `with` statement, returning a tuple |

## Instructions

### Requirements

- Python 3.10 or later
- `flake8` (code style) and `mypy` (type checking)

Only the standard library is used.

### Project structure

```
Python_Module04/
├── ex0/ft_ancient_text.py
├── ex1/ft_archive_creation.py
├── ex2/ft_stream_management.py
└── ex3/ft_vault_security.py
```

### Running the programs

First create a test file at the root of the repository (it is not part of the submission):

```bash
printf 'first fragment\nsecond fragment\n' > ancient_fragment.txt
```

Then run exercises 0 to 2 with a file name:

```bash
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
```

Exercises 1 and 2 then ask for a new file name. Leave it empty to save nothing. An existing file with the same name is replaced.

Exercise 3 takes no argument and reads `ancient_fragment.txt` from the current directory:

```bash
python3 ex3/ft_vault_security.py
```

It writes a copy of the content to `new_fragment.txt`.

### Checks

```bash
flake8 ex*/
for file in ex*/*.py; do mypy "$file"; done
```

## Key concepts

- **File object** — `open()` returns a stream object (`IO[str]` in text mode), not the content itself.
- **Closing files** — every opened file must be closed, here in a `finally` block so that it happens even after an error.
- **Standard streams** — input comes from `stdin`, results go to `stdout` and errors go to `stderr`, so they can be redirected separately.
- **`flush()`** — forces the buffered output to be written, so the prompt appears before the program waits for input.
- **`with` statement** — closes the file automatically when the block ends, even if an exception is raised.
- **Errors** — `OSError` covers missing files and denied permissions; `ValueError` covers content that cannot be decoded as text.

## Resources

- [Python tutorial — Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Python documentation — `sys` streams](https://docs.python.org/3/library/sys.html#sys.stdin)
- [Python documentation — `with` statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement)
- [PEP 343 — The "with" Statement](https://peps.python.org/pep-0343/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI (Claude, by Anthropic) was used to help write this README, to explain the concepts covered by the project and to suggest code improvements.
