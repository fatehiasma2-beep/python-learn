# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 17:03:17 2026

@author: PC123
"""

class book ():
    def __init__(self ,page):
        self.pages =page
        
mybook  =book(200) 
print (mybook.pages)       

yourbook = book(100)
print(yourbook.pages)


class person():
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def moerfi(self):
        print ("my name is" ,self.name)
        print("i am is ",self.age," old yare")
            
p1 =person("asma", 18)

p1.moerfi()

