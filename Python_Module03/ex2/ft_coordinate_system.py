#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_coordinate_system.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/01 13:19:34 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:33:28 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


import math


def get_player_pos() -> tuple[float, ...]:
    while True:
        user_input = input("Enter new coordinates "
                           "as floats in format 'x,y,z': ")
        commas = user_input.count(",")

        if commas != 2:
            print("Invalid syntax")
            continue

        parts = user_input.split(",")
        coords: tuple[float, ...] = ()

        for part in parts:
            try:
                value = float(part)
                coords += (value,)
            except ValueError as e:
                print(f"Error on parameter '{part}': {e}")
                break
        else:
            return coords


def calculate_distance(first_pos: tuple[float, ...],
                       second_pos: tuple[float, ...]) -> float:
    x1, y1, z1 = first_pos
    x2, y2, z2 = second_pos
    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("")

    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    print(f"It includes: X={first_pos[0]}, "
          f"Y={first_pos[1]}, Z={first_pos[2]}")
    center = (0, 0, 0)
    dist_center = round(calculate_distance(center, first_pos), 4)
    print(f"Distance to center: {dist_center}")
    print("")

    print("Get a second set of coordinates")
    second_pos = get_player_pos()
    dist = round(calculate_distance(first_pos, second_pos), 4)
    print(f"Distance between the 2 sets of coordinates: {dist}")


if __name__ == "__main__":
    main()
