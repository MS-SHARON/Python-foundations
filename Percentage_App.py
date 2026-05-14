print("\n PERCENTAGE CALCULATOR \n")

#The user inputs the number and the percentage
try:
    number = float(input("Enter the original number: "))
    percent = float(input("Enter the percentage you want to calculate (e.g., 25 for 25%): "))
except ValueError:
    print("Invalid input. Please enter numeric values only.")
    exit()

# Calculation for the percentage
result = (percent / 100) * number

#The result
print(f"\n {percent}% of {number} is  {result:.2f} ")

