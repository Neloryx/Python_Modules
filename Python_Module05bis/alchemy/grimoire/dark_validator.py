# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  dark_validator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 12:13:58 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:35:05 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    lowered = ingredients.lower()
    for item in dark_spell_allowed_ingredients(ingredients):
        if item in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
