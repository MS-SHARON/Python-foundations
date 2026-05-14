#Qn.1:Create a list of 6 random numbers. Using a for loop with range (len()),print each number with it's index then print only numbers greater than 10.

#Creating a list of 6 random numbers between 1 and 50
numbers_list = [37, 15, 13, 22, 9, 48] 

 #Using range(len()) to get index,the value.All numbers with their positions.
for i in range (len(numbers_list)):
    print(f"{i}:{numbers_list[i]}")

 #Condition for printing only numbers greater than 10
for num in numbers_list:
   if num > 10:
      print (num)   
print("\n\n")

#Qn2:Using range(), generate numbers 1 to 50. Print only numbers  divisible by 4 but not divisible by 8
for num in range (1, 51):
    if num % 4 == 0 and num % 8 !=0: #Condition for the number being divisible by 4 and not divisible by 8.Both these must be true for the num to display in the output.
       print(num, end=" ") #Using the end="" function to mantain output on the sameline.
print("\n\n")     

#Qn3:Given two lists:colors =['blue','green', 'yellow'] and objects ['car', 'house', 'shirt'],use a nested loop to combine them. Skip any combination where the color is 'green'.
colors =['blue', 'green', 'yellow']
objects =['car','house', 'shirt']

#This nested loop, the outer loop goes through the colors and the inner loopgoes through the objects for each color.Tests if the condition is true,the continue function skips green completely.
for color in colors:
   for obj in objects:
      if color=='green':
         continue
      print (f"{color} {obj}")
print("\n\n")

#Qn4:Using nested loops, print a pattern of stars () in a square shape of size 5*5. Then modify it to print only the diagonal stars.
#Printing 5by5 square of stars
for row in range (5):
   for col in range(5):
      print("*", end=" ") #Using the end="" function to mantain output on the sameline.
   print() #This prompts going to the next line after each row.
   
#printing diagonal stars.
for row in range(5):
   for col in range(5):
      if row == col:
         print ("*", end=" ")
      else:
         print("", end=" ")                  
   print()
print("\n\n")
#Qn5:Given two lists: scores1=[10,20,30] and scores2 =[5,15,25],use nested loops to print the sum of each pair. Then print the sum of each pair. Then print only that are greater than 30.
scores1 = [10, 20, 30]
scores2 = [5, 15, 25]

#Condition for all possible sums of the scores 1 and 2
for s1 in scores1:
   for s2 in scores2:
      
      print(f"{s1} +{s2} ={s1 + s2}")

 #Condition for sums that are only greater than 30
for s1 in scores1:
    for s2 in scores2:
       total = s1 + s2     
    if total > 30:
      print(f"{total}")

        
