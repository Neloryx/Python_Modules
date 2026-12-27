#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_kaboom_0.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 12:25:13 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:35:56 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from alchemy.grimoire import light_spell_record

print("=== Kaboom 0 ===")
print("Using grimoire module directly")
result = light_spell_record("Fantasy", "Earth, wind and fire")
print(f"Testing record light spell: {result}")
