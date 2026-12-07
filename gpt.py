# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 18:14:06 2026

@author: BabakMehr
"""

count1 = 0
count2 = 0
name = ["asma", "ali", "asma", "asma", "ali"]

for a in name:
    if a == "asma":
        count1 = count1 + 1
    elif a == "ali":
        count2 = count2 + 1

for a in name:
    if a == "asma":
        print(a)
        break

for a in name:
    if a == "ali":
        print(a)
        break

print(count1)
print(count2)