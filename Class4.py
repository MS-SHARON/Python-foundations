#FOOD
foods = ["Rice", "Beans", "Chicken","Matooke", "Turkey"]


print("\n---FOOD---")

for food in foods:
    if food == "Matooke":
        print('Matooke,This is my Favorite!')
    else:
        print(food)

#SPACER
print("\n\n")

#CHARACTER
print("\n---NAME---")
name ="Sharon"
for c in name:
    if c=="a":
        print('I dont want to see char a')
    print(c)

#SPACER
print("\n\n")


#NUMBERS
for x in range(1, 10, 34):
    print(x)

#SPACER
print("\n\n")

# range from 0 to 4
for i in range(5):
    print(i)  

    #SPACER
print("\n\n")

# range from 2 to 5
for n in range(2, 6):
    print(n)  

    #SPACER
print("\n\n")

# range even numbers from less than 10
for k in range(0, 10, 2):
    print(k)  

#SPACER
print("\n\n")

#Count backwards
for m in range(10, 0, -1):
    print(m)  
