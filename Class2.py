name = input("Enter your name: ")
age = int(input("Enter your age: "))
temp = float(input("Enter the temperature of your state: "))

#STRING CONCATENATION (using +) 
# Age is int, so we use str(age).
print("My name is " + name + ". I am " + str(age) + " years old.\nThe value of my temperature is " + str(temp) + "\n")

#SIMPLE CALCULATOR (addition only)
f_num = input("Enter the first number: ")
s_num = input("Enter the second number: ")

result = int(f_num) + int(s_num)
print(f'The addition of {f_num} and {s_num} is {result}')

# try/except with type conversion 
try:
    f_n = int(input("Enter your name: "))  
    print(f_n)
except TypeError:
    print("The types are incompatible")
except ValueError:
    print("You need to enter a number")