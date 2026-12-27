#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_ancient_text.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/02 11:42:58 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:33:44 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import sys
from typing import IO


def read_file(path: str) -> None:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{path}'")
    file: IO[str] | None = None
    try:
        file = open(path)
        content = file.read()
        print("---")
        print("")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
    except (OSError, ValueError) as e:
        print(f"Error opening file '{path}': {e}")
    finally:
        if file is not None:
            file.close()
            print(f"File '{path}' closed.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    read_file(sys.argv[1])


if __name__ == "__main__":
    main()
