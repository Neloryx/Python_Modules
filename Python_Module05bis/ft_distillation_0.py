#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_distillation_0.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 11:26:30 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:35:54 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from alchemy.potions import healing_potion, strength_potion

print("=== Distillation 0 ===")
print("Direct access to alchemy/potions.py")
print(f"Testing strength_potion: {strength_potion()}")
print(f"Testing healing_potion: {healing_potion()}")
