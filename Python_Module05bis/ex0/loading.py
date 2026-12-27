#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  loading.py                                        :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/06 11:29:55 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:35:13 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import importlib

REAGENTS = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def check_reagents() -> list[str]:
    """Print the status of each reagent and return the missing ones."""
    missing = []
    print("Checking dependencies:")
    for name, description in REAGENTS.items():
        try:
            module = importlib.import_module(name)
            version = getattr(module, "__version__", "unknown")
            print(f"[OK] {name} ({version}) - {description}")
        except ImportError:
            print(f"[MISSING] {name}")
            missing.append(name)
    return missing


def show_missing(missing: list[str]) -> None:
    print()
    print("Some reagents are missing. Install them with:")
    print(f"pip: pip install {' '.join(missing)}")
    print("     or: pip install -r ex0/requirements.txt")
    print("Poetry: poetry install")


def show_comparison() -> None:
    print()
    print("pip vs Poetry:")
    print("requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("pyproject.toml declares the same constraints, and Poetry pins "
          "the resolved")
    print("versions in poetry.lock so every install is identical.")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    missing = check_reagents()
    if missing:
        show_missing(missing)
    show_comparison()
    if not missing:
        print()
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
