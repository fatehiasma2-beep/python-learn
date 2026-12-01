# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 12:27:38 2026

@author: BabakMehr
"""

 
nomre ={"ali":
        
       {"riazi":18,
        "tarikh":20},
    "reza":
        {"riazi":17,
         "tarikh":18},
        }
    
print(nomre["reza"]["riazi"])
    
print(nomre["reza"]["tarikh"])


print(nomre.items())

print("---------------")
print(nomre.keys())

print("---------------")

print(nomre.values())


name =input("enter your name")
fname =input("enter your fname")

person ={"name":name,
         "fname":fname,}
print(person)
