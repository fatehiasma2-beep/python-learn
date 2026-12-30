# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 17:03:21 2026

@author: PC123
"""

 #سوال 1
def masahat(a,b):
    m =a*b
    return m
print(masahat(2, 3))
print("-----------------------")
#سوال 2

a=lambda x: x*3 
print(a(7))
print("----------------------")
#سوال3
mlist =[1,2,3,4,5,6,7,8]
evan=filter(lambda x:x%2==0,  mlist)
print(list(evan))

print("-----------------")
#سوال4

my_list = [10,14,16,8,19]
prson= map(lambda x:x+2, filter(lambda x:x>=12, my_list))
print(list(my_list))
print("-----------------------")

#سوال 5

def jam (*args):
    total=0
    for i in args:
            total +=i
    return total    
print(jam(2,5))
print("----------------")

#سوال 6
   
def miangin(*args):
    total=0
    for i in args:
        total +=i     
    return total/len(args)  
print(miangin(3,5))  
    
     












    
    