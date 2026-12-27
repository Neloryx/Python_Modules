# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  flame.py                                          :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/20 08:36:02 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:36:53 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from .creature import Creature


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        return "Pyrodon uses Flamethrower!"
