# Python Lesson 1 /w Sean (Printing & Variables)

# Good References
#       https://www.w3schools.com/python/default.asp
#       https://quickref.me/python      

# Variable Types
# Text
#       String  (str)       - var = str("This is a String")
#
# Numbers
#       Integer (int)       - var = int(1)
#       Float   (float)     - var = float(1.0)
#       Complex (complex)   - var = complex(1j)
#
# Booleans
#       Boolean (bool)      - var = True (or) False
#
# Collections
#       List (mutable)      - var = ["apple", "banana", "orange"]
#       Tuple (immutable)   - var = ("apple", "banana", "orange")
#       Set (unique items)  - var = {"apple", "banana", "orange"}
#       Dict(key/value)     - var = {"fruit1": "apple", "fruit2": "banana"}

# Arithmetic Operators 
# + (Addition)
# - (Subtraction)
# * (Multiplication)
# / (Division)
# % (Modulus - aka remainder after division)
# ** (Exponentiation)
# // (Floor division - aka Divides numbers, then rounds down to nearest whole number)


# PRINTING ------------------------------------------------------------

# Basic Printing to console
print("---------- Basic Printing ----------")
print("Hello World")
# '\n' indicates a "New" line
print("Hello\nWorld")


# VARIABLES ------------------------------------------------------------

# How to assign variables
aInteger = 1
aFloat = 1.0
aBoolean = True
aString = "Hey this is a string!"

# CONSTANT Variables - CONSTANTS should never change. We use all caps for constants as a naming convention
# An example of a constant would be something like Tax rate.
SEANS_NAME = "Sean"
TAX_RATE = 1.18 #18%

# 'Printing' using string variables.
# Python will figure out what type of variable you are creating automatically based off its value.
# You can assign a variable explicitly, but it is unnecessary - ie. var = str("Hello World")
helloWorld = "Hello World"
hello = "Hello"
world = "World"
print("\n---------- Printing with Variables (strings) ----------")
print(helloWorld)
print(hello, world)
print("Hello", world)

# Printing calculations with int variables.
num1 = 5
num2 = 10
print("\n---------- Printing with Variables (ints) ----------")
print(num1 + num2) # Addition - Should equal 15
print(num1 * num2) # Multiplication - Should equal 50

# Mixed printing! Separate each variable/string with a comma (,)
print("\n---------- Printing with mixed variables ----------")
print(num1, "+", num2, "=", (num1 + num2)) # Addition - Should equal 15
print(num1, "*", num2, "=", (num1 * num2)) # Multiplication - Should equal 50

# Best Practice - using fString (formatted string) - MUCH cleaner and easier to read/comprehend
# To do an f string, you out an "f" before your quotes, and then any variables you wish to reference, just put them
# inside curly brackets {} like this example!
print("\n---------- Printing with fString ----------")
print(f"{num1} + {num2} = {num1 + num2}")

# You can also do your calculation while assigning the variable!
print("\n---------- Printing with calculated variables ----------")
numAdd = num1 + num2
numMultiply = num1 * num2
print(f"Result of {num1} + {num2} is {numAdd}")
print(f"Result of {num1} * {num2} is {numMultiply}")

# You can also see what 'Type' of variable you are using, by using the syntax "type(variable)"
print("\n---------- Printing Variable Types ----------")
print(f"The variable 'aInteger' is a {type(aInteger)}, while 'aString' is a {type(aString)}")

# You can 'convert' variables into separate types, by specifying what you are trying to convert
# them into. For example, num1 = str(num1) will force num1 to be reckognized as a string.
print("\n---------- Converting Variables ----------")
print(f"num1 is currently a {type(num1)}")
print("Converting...")
num1 = str(num1)
print(f"num1 is now a {type(num1)}")
# If you try and add the numbers together now it wont work! You can't do math with a 'string'.
# print(num1 + num2)# - Wont work anymore, go ahead try it!

# Fun Fact - While you can't do "Math" with strings, you can 'add' them together (concatenate)
print("\n---------- Concatenation ----------")
print(hello + world) #Will smush the strings together


# LISTS ------------------------------------------------------------

# Making Lists! Note: Lists CAN contain a mix of variables
# Lists 'index' starts at 0
# For example...
# The list           [1, 2, 3, 4, 5]
# The indexes would be [0, 1, 2, 3, 4]
randomList = ["Sean", 5, 10, 15, "Mark"]
nameList = ["Sean", "Jeff", "Tom"]
numberList = [2, 81, 27, 13, 40]

# You can also display a certain entry of a list by specifying which entry.
print("\n---------- List with specified index ----------")
print(f"Index #2 in {randomList} is '{randomList[2]}'")
# This Would display the 3rd value (reminder: list index starts at 0) in the list (which should be 10)


# SORTING ------------------
# You can also "Sort" lists of the same variable types with .sort()
print("\n---------- Integer Lists ----------")
print(f"Unsorted list of numbers: {numberList}")
numberList.sort()
print(f"Sorted list of numbers: {numberList}")
print("\n---------- Printing String Lists ----------")
print(f"Unsorted list of names: {nameList}")
nameList.sort()
print(f"Alphabetically sorted list of names: {nameList}")


# APPENDING (ADD) ------------------
# If you need to add to a list, you can either .append() or .extend([])
print("\n---------- List with additions ----------")
appendList = [1, 2, 3]
print(f"Original list before appending: {appendList}")

# .append() is to add 1 entry to your list
appendList.append(4) 
print(f"List after 'appending' the value 4: {appendList}")

# .extend([]) allows you to add multiple entries to your list
appendList.extend([5, 6, 7]) 
print(f"List after 'extending' 5, 6, 7: {appendList}")


# APPENDING (REMOVE) ------------------
# If you need to remove items from a list, you can .remove(), del, pop, or clear
print("\n---------- List with removals ----------")
appendList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Original list before removing anything: {appendList}")

# .remove() removes a value from your list (ie. this will remove the number 10)
appendList.remove(10) 
print(f"List after 'removing' the number 10: {appendList}")

# del removes an item at the specific index value.
del appendList[-1] # Using a negative index number will start from the end of the list
print(f"List after 'deleting' the last indexed value (9): {appendList}")

# you can also use del to 'slice' multiple values from a list
del appendList[5:8] # Start:Stop - Will delete first, second, third index values. (Not 4th as it stops)
print(f"List after 'slicing' the last 3 values in the list (6, 7, 8): {appendList}")

# .pop() will "pop" a number out of the list, but not delete it.
print(f"List before being popped {appendList}")
poppedNumber = appendList.pop()
print("Popping last entry...")
print(f"Popped {poppedNumber} from the list!")
print(f"List after 'popping' the last index value out of the list: {appendList}")

# .clear() will remove all items from a list
appendList.clear()
print(f"List after 'clearing': {appendList}. \nWhoa thats crazy the list is empty!")


# FINAL TASKS ------------------------------------------------------------

# VARIABLES TASK
# Step 1: Make a formatted string print statement that uses both strings and integers to say...
# My name is ______. If you add ____ and ___ together, you will get 25!
# Hint - Create 4 variables (1 string, 3 integers)

# LISTS TASK
# Step 1: Make a list of 3 of your favorite things
# Step 2: Sort the list
# Step 3: Display the full list
# Step 4: Display your favorite item from the list with a printed statement 
# Example: "My favorite thing is _______"
# Hint - Lists index starts at 0)


# FINAL TASKS (ANSWERS) ------------------------------------------------------------

# ---------- Answer - VARIABLES ----------
# print("\n---------- VARIABLE task ----------")
# myName = "Sean"
# number1 = 12
# number2 = 13
# result = number1 + number2
# print(f"My name is {myName}. If you add {number1} and {number2} together, you will get {result}!") 

# ---------- Answer - LISTS ----------
# print("\n---------- LIST task ----------")
# taskList = ["Kraft Dinner", "Video Games", "Cats"]
# print("My 3 favorite things in life are...")
# print(taskList)
# taskList.sort()
# print(f"But by far, my favorite thing is {taskList[2]}.\n")