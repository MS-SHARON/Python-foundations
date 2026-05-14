#Creating and printing a list of fruits.
fruits =["apple","banana","orange","grape","mango"]
print(f"Fruit list:{fruits}")
print(f"Length of the fruit list is:{len(fruits)} fruits")

print("\n")
#Adding a new fruit using append()
fruits.append("strawberry")
print(f"New list:{fruits}")

print("\n")
#Inserting a fruit at position 2
fruits.insert(2,"kiwi")
print(f"New list:{fruits}")

print("\n")
#Removing the last item using pop()
#pop() removes and returns the last element if no index specified
removed_fruit = fruits.pop()
print(f"Removed fruit is:{removed_fruit}")
print(f"The new list is: {fruits}")

print("\n")
#Removing a specific fruit using remove()
# remove() deletes the first occurrence of the specified value
fruits.remove("orange")
print( f"The new list is:{fruits}")

print("\n")
#Creating a list of numbers and sorting them in ascending order.
numbers = [64,23,12,45,9,87,34]
print(f"The numbers in the list are:{numbers}")
numbers.sort()
print(f"The list in ascending order is:{numbers}")

print("\n")
#Reversing the order of a list using reverse()
numbers.reverse()
print(f"The reversed list is:{numbers}")

print("\n")
#Counting occurences of a number using count()
# count() returns the number of times a value appears
list =[1,3,5,3,7,3,9,1,3]
print(f"The numbers list is:{list}")
count_of_three =list.count(3)
print(f"There are {count_of_three} 3s.")
count_of_ones = list.count(1)
print (f"One appears {count_of_ones} times")

print("\n")
#Finding the index of a specific element using index()
#index() returns the first index position of the specified value.
colors =["red","blue","green","yellow","purple"]
print(f"The list of colors is:{colors}")

index_green =colors.index("green")
print(f"Green is in position number: {index_green}")

print("\n")
#Creating and combining two seperate lists
list1 =[1,2,3,4]
list2 =[5,6,7,8,9]
list1.extend(list2)
print(f"The combined list is:{list1}")
