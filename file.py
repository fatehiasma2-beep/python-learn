# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 20:45:44 2026

@author: BabakMehr
"""

file =open("asma.text","w")

file.write("hello asma ")
file.close()

file =open("asma.text","r")
file1 =file.read()
print(file1)
file.close()

file =open("asma.text","a")
file.write("hi best")
file.close()


with open("asmaa.text","w")as file2:
    file2.write("hi")
    
with open("asmaa.text","a")as file2:
    file2.write("\n hi poython")
    
    
with open("asmaa.text","r")as file2:
    file3 =file2.read()
    print(file3)
    
name =input("enter your name")
age =input("enter your age")
with open("asmaa.text","a")as file2:
    file2.write("name" + name +"\n")
    file2.write("age" +age)
    
    
    
    
    
    
    
    
    
    
    
    