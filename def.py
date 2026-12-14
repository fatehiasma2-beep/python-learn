# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 22:50:44 2026

@author: BabakMehr
"""

def opr_number(a, b, operator):

    if operator == "+":
        print(a + b)

    elif operator == "*":
        print(a * b)

    elif operator == "/":
        print(a / b)

    else:
        print("dorost nissstt")


a = int(input("enter a: "))
b = int(input("enter b: "))
operator = input("enter operator: ")

opr_number(a, b, operator)
    