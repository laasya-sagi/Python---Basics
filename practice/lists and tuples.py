#1.
# Create a List
# Create a list of 4 numbers: 10, 20, 30, 40. Print it.
# l1=[10,20,30,40]
# print(l1)
# print(type(l1))

# 2.
# Create a Tuple
# Create a tuple of 3 fruits: “apple”, “banana”, “cherry”. Print it.
# t1=("apple","banana","cherry")
# print(t1)
# print(type(t1))

# 3.
# Access Elements
# Print the first and last elements of the list [5, 10, 15, 20].
# Print the second element of the tuple (1, 2, 3, 4).
# l=[5,10,15,20]
# print(l)
# print("firstele:",l[0] , "lastele:",l[-1])
# t=(1,2,3,4)
# print(t)
# print("secondele:",t[1])

# 4.
# Update List Elements
# Change the third element of a list to a new value and print the updated list.
# Try changing an element in a tuple. What happens? Write a note.
# l=[1,2,3,4,5]
# l[3]="replaced"
# print(l)
# t=(1,2,3,4,5)             #List → mutable → elements can be changed  #Tuple → immutable → elements cannot be changed
# t[3]="replaced"           #You cannot update, delete, or add elements in a tuple.
# print(t)

# 5.
# Length
# Find and print the number of elements in a list [1,2,3,4,5] and in a tuple (10,20,30).
# my_list=[1,2,3,4,5]
# my_tuple=(10,20,30)
# print("no of ele in list:",len(list))
# print("no of ele in list:",len(tuple))

# 6.
# Sum Two Numbers from List
# Create a list [10, 20]. Add the two numbers using variables and print the sum.
# l=[10,20]
# res=l[0]+l[1]
# print(res)

# 7.
# Check Datatype
# Create a variable with a list and another with a tuple. Use an if statement to print “This is a list” or “This is a tuple”.
# l=[1,2,3,4]
# t=(1,2,3,3)
# if(type(l)==list):
#     print("This is a list")
# else:
#     print("NO")
# if(type(t)==tuple):
#     print("This is a Tuple")
# else:
#     print("N0")


#8.
# Check Number Type in List
# Create a list [1, "hello", 2.5, 3]. Use if statements to print only the integers.
# l1=[1,"hello",2.5,3]
# if(type(l1[0])==int):
#     print(l1[0])
# else:
#     print(f"{l1[0]} is not integer.")
# if(type(l1[1])==int):
#     print(l1[1])
# else:
#     print(f"{l1[1]} is not integer.")
# if(type(l1[2])==int):
#      print(l1[2])
# else:
#     print(f"{l1[2]} is not integer.")     
# if(type(l1[3])==int):
#     print(l1[3])
# else:
    # print(f"{l1[3]} is not integer.") 

# 9.
# Check if Value Exists
# Create a list [“red”, “blue”, “green”]. Ask the user to enter a color. 
# Print “Found” if it exists, else “Not found”.
# l=["red","blue","green"]
# color=input("Enter a color:")
# if(color==l[0]):
#     print("FOUND")
# elif(color==l[1]):
#     print("FOUND")
# elif(color==l[2]):
#     print("FOUND")
# else:
#     print("NOT FOUND")

# (OR)

# l=["red","blue","green"]
# color=input("Enter a color:")
# if color in l:
#     print("found")
# else:
#     print("not found")

# 10.
# Compare List Elements
# Create a list [10, 20, 30]. Check if the first element is greater than 15. Print the result.
# ls=[10,20,30]
# if(ls[0]>15):
#     print(f"{ls[0]} is greater than 15.")
# else:
#     print(f"{ls[0]} is NOT grester than 15.")


# 11.
# Check Tuple Max
# Create a tuple (5, 15, 25). Check if the largest number is greater than 20. Print “Yes” or “No”.
# t=(5,15,25)
# if max(t)>20:     # max checks all the elements in tuple.
#     print("yes")
# else:
#     print("no")

# it works for LIST.

# l=[1,4,6]
# if max(l)>20:
#     print("yes")
# else:
#     print("no")

# 12.
# Empty List Check
# Create an empty list []. Use a conditional to print “List is empty” if it has no elements.
# l=[]
# if len(l)==0:
#     print("List is empty")
# else:
#     print("no")


# 13.
# Compare List and Tuple
# List: [10, 20, 30], Tuple: (10, 20, 30). Check if first elements are equal. Print the result.
# l1=[10,20,30]
# t=(20,20,30)
# if l1[0]==t[0]:
#     print(f"{l1[0]} is equal to {t[0]}")
# else:
#     print("NO")

# 14.
# Check Specific Value in Tuple
# Tuple: (5, 10, 15). Check if 10 exists in the tuple. Print “Yes” or “No”.
# t=(5,10,15)
# if 10 in t:
#     print("yes")
# else:
#     print("no")


# 15.
# Simple Math with Lists
# List: [2, 4, 6]. Create a variable total and add the first and last elements. Print total.
l=[2,4,6]
total=l[0]+l[len(l)-1]
print(f"{l[0]}+{l[len(l)-1]}={total}")