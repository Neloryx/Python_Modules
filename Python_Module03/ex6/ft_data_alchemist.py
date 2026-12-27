#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_data_alchemist.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/02 10:42:05 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:33:35 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    print("")

    players = [
        "Alice", "bob", "Charlie", "dylan", "Emma",
        "Gregory", "john", "kevin", "Liam"
        ]
    print(f"Initial list of players: {players}")

    all_capitalized = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_capitalized}")

    only_capitalized = [name for name in players if name == name.capitalize()]
    print(f"New list of capitalized names only: {only_capitalized}")
    print("")

    scores = {name: random.randint(0, 10000) for name in all_capitalized}
    print(f"Score dict: {scores}")

    average = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {average}")

    high_scores = {
        name: score
        for name, score in scores.items()
        if score > average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
