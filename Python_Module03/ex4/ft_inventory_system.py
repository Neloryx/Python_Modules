#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_inventory_system.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/02 08:28:27 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:43:52 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import sys


def parse_args(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        colon = arg.count(":")
        if colon != 1:
            print(f"Error - invalid parameter '{arg}'")
            continue
        name, raw_quantity = arg.split(":")

        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue

        try:
            quantity = int(raw_quantity)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue

        inventory[name] = quantity
    return inventory


def display_stats(inventory: dict[str, int]) -> None:
    if len(inventory) == 0:
        return

    total = sum(dict.values(inventory))
    items = len(inventory)
    print(f"Total quantity of the {items} items: {total}")

    if total == 0:
        for key in inventory:
            print(f"Item {key} represents 0.0%")
    else:
        for key in inventory:
            quantity = inventory[key]
            print(f"Item {key} represents {round(quantity / total * 100, 1)}%")

    first = list(inventory.keys())[0]
    most_name = first
    most_qty = inventory[first]
    least_name = first
    least_qty = inventory[first]

    for key in inventory:
        quantity = inventory[key]
        if quantity > most_qty:
            most_name = key
            most_qty = quantity
        if quantity < least_qty:
            least_name = key
            least_qty = quantity

    print(f"Item most abundant: {most_name} with quantity {most_qty}")
    print(f"Item least abundant: {least_name} with quantity {least_qty}")


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory = parse_args(sys.argv[1:])
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    display_stats(inventory)
    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
