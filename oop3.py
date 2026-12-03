# BankAccount details owner, bank acc, balance, history
from datetime import date, datetime


class Client:
    def __init__(self, name:str, kra_pin:str, dob:str, gender:str):
        self.name = name
        self.kra_pin = kra_pin
        self.dob = dob
        self.gender = gender
    def print_details(self):
        print(self.name)
        print( self.kra_pin)
        print(self.dob)
        print(self.gender)

    def calc_age(self):
        today= date.today()
        birth_date=datetime.strptime(self.dob, "%d-%m-%Y")
        age=today.year - birth_date.year
        return age
                        


class Bank_Account:
    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        self.balance += abs(amount) 

    def withdraw(self, amount):
        if amount>self.balance:
            print("Insufficient funds")
        else:   
            self.balance -= abs(amount)
    
    def print_details(self):
        # print(self.owner.name)
        self.owner.print_details()
        print(self.account_number)
        print(self.balance)


owner1=Client(name="John Doe", kra_pin="A123456789", dob="01-01-1990", gender="Male")

owner2=Client(name="Jane Smith", kra_pin="B987654321", dob="02-02-1992", gender="Female")

account1=Bank_Account(owner=owner1, account_number="1234567890", balance=1000)

account2=Bank_Account(owner=owner1, account_number="0765432098", balance=7000)

account3=Bank_Account(owner=owner2, account_number="0987654321", balance=2000)

account1.deposit(10000)
account2.deposit(5000)
account3.deposit(2000)

account1.print_details()
account1.withdraw(1000)
account1.print_details()

print( "owner1 age:", owner1.calc_age())
# dob='01/01/1990' #d/m/y
# today= date.today()
# print(today)

# # convert string to date object
# birth_date=datetime.strptime(dob, "%d/%m/%Y")

# age=today.year - birth_date.year
# print(age)

# # accurate_age = today - birth_date
# # print(accurate_age)

print(account1.owner.calc_age())
