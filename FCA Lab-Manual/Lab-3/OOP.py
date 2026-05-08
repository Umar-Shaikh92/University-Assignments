# 1ST YEAR SZIC
# MUHAMMAD UMAR



# ENCAPSULATION

# Q1. Create a class BankAccount with:
# Public variable balance
# Methods to deposit and withdraw money
# Display the balance

class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def display(self):
        print("Balance:", self.balance)
        

acc = BankAccount(2000)
acc.deposit(500)
acc.withdraw(250)
acc.display()






# POLYMORPHISM
# FUNCTION OVERLOADING

# Q2.
# Write a function multiply() that:
# Multiplies 2 numbers
# Multiplies 3 numbers (optional argument)

def multiply(a, b, c=None):
    if c is not None:
        return a*b*c
    else:
        return a*b
    

print(multiply(5, 10))









# FUNCTION OVERRIDING

# Q3.
# Create a class Vehicle with method start()
# Override it in class Car to print a different message.

class Vehicle:
    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):
    def start(self):
        print("Car is starting with key")


c = Car()
c.start()






# Q4.
# Create a class Shape with method area()
# Override it in: Rectangle,Circle

class Shape():
    def area(self):
        print('This is a Shape')
        
class Rectangle():
    def area(self):
        l = 5
        w = 3
        print("Area of Rectangle is", l * w)
        
class Circle():
    def area(self):
        radius = 2
        print("Area of Circle:", 3.14 * radius * radius)
        
        
# object
r = Rectangle()
c = Circle()

r.area()
c.area()