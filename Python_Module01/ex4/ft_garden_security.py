#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_security.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/24 11:09:24 by thdeglos        #+#    #+#               #
#  Updated: 2026/11/24 11:28:54 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height set to default value (0)")
        else:
            self._height = height * 1.0
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age set to default value (0)")
        else:
            self._age = age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height * 1.0
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected\n")
        else:
            self._age = age
            print(f"Age updated: {age} days\n")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def describe(self) -> str:
        return f"{self._name}: {self._height:.1f}cm, {self._age} days old"

    def show(self) -> None:
        print(self.describe())


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print(f"Plant created: {rose.describe()}\n")
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-5)
    rose.set_age(-5)
    print(f"Current state: {rose.describe()}")
