#Task 1: Perform Basic Mathematical Operations

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

if num2 != 0:
    division = num1 / num2
else:
    division = "undefined "
print("\nResults:")
print(f"The Addition of your number:",addition)
print(f"The Subtraction of your number:", subtraction)
print(f"The Multiplication of your number:",multiplication)
print(f"The Division of your number:",division)

#Task 2: Create a Personalized Greeting

name1 = str(input("Enter the first name: "))
name2 = str(input("Enter the last name: "))
full_name = name1 + " " + name2
print (f"hello!{full_name} welcome to python program")