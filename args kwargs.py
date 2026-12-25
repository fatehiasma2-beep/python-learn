# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 19:55:20 2026

@author: BabakMehr
"""

def clculate_args_kwargs(*args , **kwargs):
    print(f"args is :{args}")
    print(f"kwargs is :{kwargs}")
    for i in args:
        if "args" in args:
            return args
        if "kwargs" in kwargs:
            return kwargs
clculate_args_kwargs(1 , 2, a="asma" , b="ava")  