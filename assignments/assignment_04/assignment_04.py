#!/usr/bin/env python
# coding: utf-8

# 
# # DATA 602 – Advanced Programming Techniques
# ## Assignment 4: Python Classes
# 
# **Student:** Muhammad Suffyan Khan  
# **Course:** DATA 602 – Fall 2026  
# **Instructor:** Professor Nicholas Schettini  
# 
# ### Question 1: BankAccount Class
# 
# Create a BankAccount class with four attributes:
# bankname, firstname, lastname, and balance.
# 
# The class includes methods for deposits, withdrawals,
# and displaying account information.
# 

# In[1]:


class BankAccount:
    def __init__(self, bankname, firstname, lastname, balance=0):
        self.bankname = bankname
        self.firstname = firstname
        self.lastname = lastname
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: ${amount:.2f}")
        else:
            print("Invalid deposit amount.")

    def withdrawal(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrawn: ${amount:.2f}")

    def __str__(self):
        return (
            f"Bank: {self.bankname}\n"
            f"Owner: {self.firstname} {self.lastname}\n"
            f"Balance: ${self.balance:.2f}"
        )


# In[2]:


# Create a bank account
account = BankAccount("Chase", "Muhammad", "Khan")

print("Initial Account:")
print(account)

print("\nTransaction Tests:")
account.deposit(1000)
account.deposit(500)
account.withdrawal(300)
account.withdrawal(1500)  # Should be rejected
account.deposit(-50)       # Invalid deposit
account.withdrawal(0)      # Invalid withdrawal

print("\nFinal Account:")
print(account)


# 
# ### Question 2: Box Class
# 
# This question implements a Box class using object-oriented programming.
# 
# The class includes methods to render a box, invert its dimensions,
# calculate area and perimeter, double its size, compare two boxes,
# print and return dimensions, combine boxes, and calculate the diagonal.
# 

# In[3]:


import math

class Box:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Display the box using asterisks
    def render(self):
        for _ in range(self.width):
            print("*" * self.length)

    # Switch length and width
    def invert(self):
        self.length, self.width = self.width, self.length

    # Calculate area
    def get_area(self):
        return self.length * self.width

    # Calculate perimeter
    def get_perimeter(self):
        return 2 * (self.length + self.width)

    # Double both dimensions
    def double(self):
        self.length *= 2
        self.width *= 2
        return self.get_dim()

    # Compare two boxes
    def __eq__(self, other):
        if not isinstance(other, Box):
            return NotImplemented
        return self.length == other.length and self.width == other.width

    # Print dimensions
    def print_dim(self):
        print(f"Length: {self.length}, Width: {self.width}")

    # Return dimensions as a tuple
    def get_dim(self):
        return (self.length, self.width)

    # Add another box's dimensions
    def combine(self, other):
        self.length += other.length
        self.width += other.width

    # Calculate the diagonal using Pythagorean theorem
    def get_hypot(self):
        return math.sqrt(self.length**2 + self.width**2)


# In[4]:


# Create the three required boxes
box1 = Box(5, 10)
box2 = Box(3, 4)
box3 = Box(5, 10)

print("Initial Box Dimensions:")
print("Box 1:", end=" ")
box1.print_dim()
print("Box 2:", end=" ")
box2.print_dim()
print("Box 3:", end=" ")
box3.print_dim()

# Compare boxes
print("\nBox Comparisons:")
print("box1 == box2:", box1 == box2)
print("box1 == box3:", box1 == box3)

# Test area, perimeter, and diagonal
print("\nBox 1 Measurements:")
print("Area:", box1.get_area())
print("Perimeter:", box1.get_perimeter())
print("Diagonal:", round(box1.get_hypot(), 2))

# Test rendering
print("\nBox 2 Render:")
box2.render()

# Combine box3 into box1
print("\nCombining box3 into box1:")
box1.combine(box3)
print("Box 1 dimensions:", box1.get_dim())

# Double box2
print("\nDoubling box2:")
box2.double()
print("Box 2 dimensions:", box2.get_dim())

# Combine box2 into box1
print("\nCombining box2 into box1:")
box1.combine(box2)
print("Final Box 1 dimensions:", box1.get_dim())

# Test invert using a separate box
print("\nTesting invert:")
test_box = Box(2, 5)
print("Before invert:", test_box.get_dim())
test_box.invert()
print("After invert:", test_box.get_dim())


# In[ ]:




