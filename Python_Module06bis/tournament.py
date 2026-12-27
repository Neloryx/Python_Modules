#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  tournament.py                                     :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/20 15:42:29 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:37:45 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (
    BattleStrategy,
    NormalStrategy,
    AggressiveStrategy,
    InvalidStrategyError,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def label(opponent: Opponent) -> str:
    factory, strategy = opponent
    return f"({factory.create_base().name}+{strategy.name})"


def show(opponents: list[Opponent]) -> None:
    print(" [ " + ", ".join(label(o) for o in opponents) + " ]")


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strategy_a = opponents[i]
            factory_b, strategy_b = opponents[j]
            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()
            print("\n* Battle *")
            print(creature_a.describe())
            print(" vs.")
            print(creature_b.describe())
            print(" now fight!")
            try:
                strategy_a.act(creature_a)
                strategy_b.act(creature_b)
            except InvalidStrategyError as e:
                print(f"Battle error, aborting tournament: {e}")
                return


def main() -> None:
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    basic: list[Opponent] = [(flame, normal), (transform, aggressive)]
    show(basic)
    battle(basic)

    print("\nTournament 1 (error)")
    error: list[Opponent] = [(transform, aggressive), (flame, aggressive)]
    show(error)
    battle(error)


if __name__ == "__main__":
    main()
