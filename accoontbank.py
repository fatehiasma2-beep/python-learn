# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 19:59:37 2026

@author: BabakMehr
"""


class bankaccount():
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def variz(self, account):
        self.balance += account
        print("واریز انجام شد")

    def bardasht(self, account):
        if account <= self.balance:
            self.balance -= account
            print("برداشت انجام شد")
        else:
            print("موجودی کافی نیست")

    def show_balance(self):
        print("نام صاحب حساب:", self.owner)
        print("موجودی حساب:", self.balance)


# ساخت حساب بانکی
my_account = bankaccount("Asma", 500000)

# واریز
my_account.variz(200000)

# برداشت
my_account.bardasht(100000)

# نمایش موجودی
my_account.show_balance()
