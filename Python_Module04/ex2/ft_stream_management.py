#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_stream_management.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/03 16:01:39 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:33:49 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import sys
from typing import IO


def read_file(path: str) -> str | None:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{path}'")
    file: IO[str] | None = None
    content: str | None = None
    try:
        file = open(path)
        content = file.read()
        print("---")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
    except (OSError, ValueError) as e:
        print(f"[STDERR] Error opening file '{path}': {e}", file=sys.stderr)
        content = None
    finally:
        if file is not None:
            file.close()
            print(f"File '{path}' closed.")
    return content


def transform(content: str) -> str:
    new_content = content.replace("\n", "#\n")
    if content != "" and not content.endswith("\n"):
        new_content += "#"
    print("Transform data:")
    print("---")
    print(new_content, end="" if new_content.endswith("\n") else "\n")
    print("---")
    return new_content


def save_file(path: str, content: str) -> None:
    print(f"Saving data to '{path}'")
    file: IO[str] | None = None
    try:
        file = open(path, "w")
        file.write(content)
        file.close()
        print(f"Data saved in file '{path}'.")
    except (OSError, ValueError) as e:
        print(f"[STDERR] Error opening file '{path}': {e}", file=sys.stderr)
        print("Data not saved.")
    finally:
        if file is not None:
            file.close()


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    content = read_file(sys.argv[1])
    if content is None:
        return
    new_content = transform(content)
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    name = sys.stdin.readline()
    name = name.rstrip("\n")
    if name != "":
        save_file(name, new_content)
    else:
        print("Not saving data.")


if __name__ == "__main__":
    main()
