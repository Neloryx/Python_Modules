# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  dark_spellbook.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 12:10:02 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:34:11 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients(ingredients: str) -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    result = validate_ingredients(ingredients)
    if result.endswith(" - VALID"):
        return f"Spell recorded: {spell_name} ({result})"
    return f"Spell rejected: {spell_name} ({result})"
