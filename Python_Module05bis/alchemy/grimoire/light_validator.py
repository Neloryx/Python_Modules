# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  light_validator.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 12:02:07 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:34:16 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    lowered = ingredients.lower()
    for item in light_spell_allowed_ingredients():
        if item in lowered:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
