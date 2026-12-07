# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 16:57:55 2026

@author: BabakMehr

"""

peopl ={
        "asma":(12,176),
        "ali":(17,160)
        }
for i in peopl:
    print(i,peopl[i][1])
print(peopl.keys())
print(peopl.values())

print("---------------------------")

count =0
my_list =[1,2,3,4,5,6,7,8,9,10]

for n in my_list:
    if n %2==0:
        count =count+1
        print(f"{n} is even")
        
    elif n %2 !=0:
        
        print(f"{n} is odd")
        
print("--------------------------------")        
        
count1 = 0
count2 = 0
name = ["asma","ali","asma","asma","ali"]
for a in name :
    if a =="asma":
        count = count1 + 1
    elif a =="ali":
        count1 = count2 + 1

         
print(a)
print(count)
print(count1)

        
        
        
        
        
        
        
        
        
        
       