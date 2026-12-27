# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 20:14:59 2026

@author: PC123
"""

tavan2 = lambda x : x**2

print(tavan2(3))

evan = lambda x : x % 2 == 0 

print(evan(4))


mylist =[2,3,4,5,6,7,]

res = map (lambda x : x * 2 , mylist)

print(list(res))

number =["10","20","30","40","50"]

result = map(int, number)

print(list(result))

list_number =[2,3,4,5,6,7]

res_evan = filter(lambda x : x %2 == 0, list_number)

print(list(res_evan))

scores =[1,2,12,34,2,44]

passed = filter(lambda x : x>=10 ,scores)

print(list(passed))









