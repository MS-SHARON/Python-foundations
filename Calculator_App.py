print("\n BASIC CALCULATOR \n")

# Input two numbers 
try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
except ValueError:
    print("Invalid input. Please enter numeric values only.")
    exit()

# Ask for the desired operation
print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice (1,2,3 or 4): ")

# Perform the selected operation
if choice == "1":
    result = num1 + num2
    print(f"\n{num1} + {num2} = {result}")
elif choice == "2":
    result = num1 - num2
    print(f"\n{num1} - {num2} = {result}")
elif choice == "3":
    result = num1 * num2
    print(f"\n{num1} × {num2} = {result}")
elif choice == "4":
    # Division: check for division by zero
    if num2 == 0:
        print("\nError: Cannot divide by zero!")
    else:
        result = num1 / num2
        print(f"\n{num1} ÷ {num2} = {result}")
else:
    print("\nInvalid choice. Please run the program again and select 1, 2, 3, or 4.")