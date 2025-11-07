# assignment1
1st assignment of python

#Task 1: Perform Basic Mathematical Operations


#taking input from user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
#operations

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
#checking zero

if num2 != 0:
    division = num1 / num2
else:
    division = "undefined "

    #printing

print("\nResults:")
print(f"The Addition of your number:",addition)
print(f"The Subtraction of your number:", subtraction)
print(f"The Multiplication of your number:",multiplication)
print(f"The Division of your number:",division)

#Task 2: Create a Personalized Greeting

#taking input from user

name1 = str(input("Enter the first name: "))
name2 = str(input("Enter the last name: "))

 #adding full name with a space

full_name = name1 + " " + name2

printing

print (f"hello!{full_name} welcome to python program")