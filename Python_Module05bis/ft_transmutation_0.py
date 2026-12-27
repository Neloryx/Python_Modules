#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_transmutation_0.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/11 11:30:40 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:35:59 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import alchemy.transmutation.recipes

print("=== Transmutation 0 ===")
print("Using file alchemy/transmutation/recipes.py directly")
result = alchemy.transmutation.recipes.lead_to_gold()
print(f"Testing lead to gold: {result}")
