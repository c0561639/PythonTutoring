# Python Lesson 2 /w Sean (If/Elif/Else Statements, User Input, & Functions)

# Good References
#       https://www.w3schools.com/python/default.asp
#       https://quickref.me/python  

# Comparison Operators
# == (Equal)                    - x == y
# != (Does NOT Equal)           - x != y
# >  (Greater Than)             - x > y
# <  (Less Than)                - x < y
# >= (Greater than OR Equal to) - x >= y
# <= (Less than OR Equal to)    - x <= y

# If/Elif/Else Statement ------------------------------------------------------------

# Example If Statement
print("---------- If Statement ----------")
number = 10
if number == 10:
    print("The number is equal to 10.")

# Example If/Else Statement
print("\n---------- If & Else Statement ----------")
number = 20
if number == 10:
    print("The number is equal to 10.")
else:
    print("The number is NOT equal to 10.")

# Example If/Elif/Else Statement
print("\n---------- If, Elif & Else Statement ----------")
number = 30
if number == 10:
    print("The number is 10.")
elif number == 20:
    print("The number is 20.")
else:
    print("The number is something other than 10 or 20.")


# USER INPUT ------------------------------------------------------------

# By adding input(message), you can assign a variable to a users input.
print("\n---------- User Input ----------")
userNameIs = input("Enter your name: ")
print(f"The name you entered is {userNameIs}.")

# When doing User Input, the result is automatically a string. So for calculations
# we want to convert it explicitly into an int or float
print("\n---------- User Input (Calculations) ----------")
number1 = int(input("Enter the first number you would like to add: "))
number2 = int(input("Enter the second number you would like to add: "))
addResult = number1 + number2
print(f"The result of {number1} + {number2} is {addResult}")

# Lets do an example of a simple sales tax calculator
SALES_TAX = 1.13
itemCost = float(input("What is the retail price of the item?: "))
finalCost = itemCost * SALES_TAX
print(f"The final cost with sales tax is ${finalCost:.2f}") # The :.2f is how many decimal places to format

# Now lets mix them in with each other! Lets make a grade converter
# In this example, its important to point out the order and why we started at the highest.
# Programs run from top to bottom. So by starting with the highest, we are 'eliminating' each outcome
# one by one. If the users grade is a 90, the program will only need to run until the >= 87, so it's 
# much clearer (and avoids wrong matches) to order it this way.
print("\n---------- User Input /w If Statement ----------")
userGrade = int(input("Enter your final numerical grade: "))
if   userGrade >= 94:
    letterGrade = "A+"
elif userGrade >= 87:
    letterGrade = "A"
elif userGrade >= 80:
    letterGrade = "A-"
elif userGrade >= 77:
    letterGrade = "B+"
elif userGrade >= 73:
    letterGrade = "B"
elif userGrade >= 70:
    letterGrade = "B-"
elif userGrade >= 67:
    letterGrade = "C+"
elif userGrade >= 63:
    letterGrade = "C"
elif userGrade >= 60:
    letterGrade = "C-"
elif userGrade >= 50:
    letterGrade = "D"
else:
    letterGrade = "F. oof."
print(f"Your {userGrade}% converts into a {letterGrade}.")

# Now a great pairing of User Input and If statements, is for things like menus or selections.
# Lets make a simple menu with a few choices
print("What food would you like to eat?")
print("1. Kraft Dinner")
print("2. Peanut Butter & Jam Sandwich")
print("3. Grilled Cheese")
print("4. Dino Nuggies")
menuInput = int(input("Please enter your choice: "))

if menuInput == 1:
    print("Kraft Dinner??? HELL YA")
elif menuInput == 2:
    print("PB & J?? MMMMmmm")
elif menuInput == 3:
    print("Grilled Cheese? Hope you've got ketchup!")
elif menuInput == 4:
    print("Dino Nuggies? How old are we? Who cares? NUGGIES!")
else:
    print("You didn't pick a valid option - no food for you")

# This is obviously a goofy way of using these. But hopefully you can see the logic and 
# benefits behind using it, and can see how this could be used in many different ways.


# FUNCTIONS ------------------------------------------------------------

# Functions are for creating specific 'tasks' for your program to do. This is very useful when 
# you need to do the same thing multiple times, but dont want to re-type your code over and over.
# This is also especially useful in 'Modular programming' which is a staple of the way we code these 
# days. Modular programming is when we make a block of code with a specific purpose, and then if we
# are having any issues with that part of the program, it's extremely easy to debug and correct since the
# code is isolated. When you create a function, you want to make it as simple and straight forward 
# as possible. Your function should have a >>SINGULAR<< purpose.

# To make a function we need to def (define) it with a name.
# If we are passing any variables into it, we also need to put those variables into the brackets.

# This is a simple function whose sole purpose is to print "Hello World" in the console.
def HelloWorld():
    print("Hello World")

# By typing this, it 'Calls' the function to do it's task. In this case, print "Hello World"
HelloWorld()

# However, we can be a little more complex about it. Lets say we want to make a function that
# accepts 2 variables, does the calculation, and then returns the result back.

def addNumbers(num1, num2):
    result = num1 + num2
    return result

# This looks very simple, but the power in functions, is that you can do multiple things
# with the same variables. Lets do more with those inputs and more functions.

def subtractNumbers(num1, num2):
    result = num1 - num2
    return result

def multiplyNumbers(num1, num2):
    result = num1 * num2
    return result

def divideNumbers(num1, num2):
    result = num1 / num2
    return result

num1 = int(input("What is the first number you would like to calculate?: "))
num2 = int(input("What is the second number you would like to calculate?: "))

print(f"If we add {num1} and {num2}, the result is: {addNumbers(num1, num2)}")
print(f"If we subtract {num1} from {num2}, the result is: {subtractNumbers(num1, num2)}")
print(f"If we multiply {num1} and {num2}, the result is: {multiplyNumbers(num1, num2)}")
print(f"If we divide {num1} and {num2}, the result is: {divideNumbers(num1, num2)}")

# These are simpler examples, but as you can see, there is a lot of power and control with functions.
# You are basically creating mini 'programs' within your code to do specfic things. The nice thing is,
# once you've created a function, you can re-use it as many times as you want throughout your program.


# FINAL TASK ------------------------------------------------------------

# I want you to create a program that takes a users name & 3 seperate grades and calculates
# their average grade. When you have this information, you will ask the user if they would 
# like their result to be displayed as either a percentage, or as a letter grade.
# Feel free to copy my conversion example from above so you don't have to re-type it all out. 
# Step 1: Create your User Input Function
# Step 2: Create your Grade Conversion Function
# Step 3: Create your menu for either Average Percentage, or Average Letter grade
# Step 4: Make your IF statement based on the users choice



# # ---------- Answer ----------

# # Function for User input
# def userAvgGrade():
#     print("Please input your 3 class grades (number).")
#     grade1 = int(input("What is your first grade?: "))
#     grade2 = int(input("What is your second grade?: "))
#     grade3 = int(input("What is your third grade?: "))
#     avgGradePercent = (grade1 + grade2 + grade3) / 3
#     return avgGradePercent

# # Function to convert grade
# def gradeConvert(grade):
#     if   grade >= 94:
#         letterGrade = "A+"
#     elif grade >= 87:
#         letterGrade = "A"
#     elif grade >= 80:
#         letterGrade = "A-"
#     elif grade >= 77:
#         letterGrade = "B+"
#     elif grade >= 73:
#         letterGrade = "B"
#     elif grade >= 70:
#         letterGrade = "B-"
#     elif grade >= 67:
#         letterGrade = "C+"
#     elif grade >= 63:
#         letterGrade = "C"
#     elif grade >= 60:
#         letterGrade = "C-"
#     elif grade >= 50:
#         letterGrade = "D"
#     else:
#         letterGrade = "F"
#     return letterGrade

# studentName = input("What is your name?: ")
# avgGradePercent = userAvgGrade()

# print("How would you like your grade displayed?")
# print("1. Percentage Grade (example: 90%)")
# print("2. Letter Grade (example: A)")
# menuChoice = int(input("Enter selection: "))

# if menuChoice == 1:
#     print(f"Hello {studentName}.") 
#     print(f"Your final cumulative grade for all of your classes is [{avgGradePercent:.2f}%]")
# elif menuChoice == 2:
#    print(f"Hello {studentName}.")  
#    print(f"Your final cumulative grade for all of your classes is a [{gradeConvert(avgGradePercent)}].")
# else:
#     print("Invalid selection! Try again later.")