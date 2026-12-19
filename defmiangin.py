# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 12:37:01 2026

@author: BabakMehr
"""

def miangin(add):
    javab=0
    for i in range(len(add)):
        javab+= add[i]
        return javab/len(add)
    
list=[10,20,30,40,50,60,70]
print(miangin(list))