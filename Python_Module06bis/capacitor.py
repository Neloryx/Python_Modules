#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  capacitor.py                                      :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/20 08:19:00 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:37:21 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex3 import TransformCreatureFactory
from ex3.capability import TransformCapability  # only to check with isinstance
from ex3.creature import Creature


def test_capability(creature: Creature) -> None:
    if not isinstance(creature, TransformCapability):
        print(f"{creature.name} cannot transform")
        return
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


def main() -> None:
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()

    print(" base:")
    test_capability(factory.create_base())

    print(" evolved:")
    test_capability(factory.create_evolved())


if __name__ == "__main__":
    main()
