# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 20:10:56 2026

@author: BabakMehr
"""

def add (a , b):
    result = a + b
    return result

def zarb(a,b):
    return a*b

def tafrig(a,b):
    return a-b
 
def taghsim(a,b):
    if b!=0:
       return a/b
    else: 
       return "sefr nabashe"
   
def clculeter(a , b):
    operator = input("enter your operator (+, -, *, /): ")
    if operator == "+" :
       return add(a, b)
 
    elif operator =="-" :
        return tafrig (a, b)
    
    elif operator == "*" :
        return zarb(a, b)
    
    elif operator =="/" :
       return taghsim(a, b)
    
    else :
       return "no eprator"
    
a = int(input("enter your a :"))
b = int(input("enter your b :"))

result =clculeter(a, b)

print(f" result is :{result}")

