#Task1:Create variables for your firstname and lastname. Print the type of both variables.
first_name ="Madrine"
last_name = "Sharon"

print (type(first_name))
print (type(last_name))
#Task2: Create a variable called age, assign your age, and print the type.
age = 25
print(type(age))

#Task3: Create greeting, name, and age variables. Combine them to print a sentence like:
#Good evening! Bola. I am 16 years old.
greeting = "Good evening!"
name = "Bola"
age = 16

print(greeting + " " + name + ". I am " + str(age) + " years old.")

#Task4: Write 3 Python comments describing yourself.
# I am a beginner learning Python because I want to learn python for data analysis.
# I live in Kampala,Uganda and enjoy working with data.
# My goal is to complete Python foundation course this year.

# Assignment 5: Fix the Errors

#Original code:

#print("Hello Bola)
#name = Bola
#print(name)
#age = "15"
#print(type(age))
#Problems:
#Missing closing quote in print("Hello Bola")
#Bola without quotes – Python thinks it’s a variable, not a string.
#age = "15" makes age a string, but likely it should be an integer.


print("Hello Bola")      
name = "Bola"            
print(name)              
age = 15                 
print(type(age))  

#BonusTask: Create a program that prints:
#Hello! My name is John and I am 14 years old.

print("Hello! My name is John and I am 14 years old.")