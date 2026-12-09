# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 19:41:50 2026

@author: BabakMehr
"""

num = [1, 2, 1.5, 1.66]

floats = []

for a in num:
    if type(a) != int:
        floats.append(a)

print(floats)