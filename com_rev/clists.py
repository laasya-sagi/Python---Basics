# # LEVEL 1: BASIC LIST PRACTICE QUESTIONS
# # 1. Create and Print Lists

# # Create a list of 5 numbers and print it.
# lst2=[1,2,3,4,5]
# print(lst2)

# # Create a list of 5 strings and print each value using a loop.
# lst3=["hi","hello","hey","namestey","hiiiiiii"]
# for x in lst3:
#     print(x)

# print("other way :")

# values=[x for x in lst3]
# print("values",values)

# # 2. Indexing & Slicing

# # Given a list [10, 20, 30, 40, 50], print:
# my_lst=[10,20,30,40,50]
# # first element
# print(my_lst[0])  #10
# # last element
# print(my_lst[-1]) #50
# # elements from index 1 to 3
# print(my_lst[1:4]) #20,30,40

# # Slice and print the list in reverse.
# s_list=my_lst[::-1]
# print(s_list)

# # 3. Modify Elements

# # Replace the 3rd element in a list with any new value.
# my_lst[2]="hello"
# print(my_lst)

# # Change the last element into "Python".
# my_lst[-1]="python"
# print(my_lst)

# # 4. Adding Elements

# # Append a new value to a list.
# my_lst.append("shikar")
# print(my_lst)

# # Insert a value at index 2.
# my_lst.insert(2,"hii")
# print(my_lst)

# # Extend the list using another list [100, 200].
# my_lst.extend([100,200])
# print(my_lst)

# # 5. Removing Elements

# # Remove an element by value.
# my_lst.remove(100)
# print(my_lst)

# # Remove the element at index 3.
# my_lst.pop(3)
# print(my_lst)

# # Clear the entire list.
# my_lst.clear()
# print(my_lst)

# # 🟨 LEVEL 2: INTERMEDIATE LIST QUESTIONS
# # 6. Searching

# # Count how many times 10 appears in a list.
# list_10=[22,10,13,50,6,10,22,6,10,7,10,10]
# print(f"10 appear's {list_10.count(10)} times.")

# # Find the index of 50 in a list.
# print(f"50 is present at the index {list_10.index(50)}.")


# # 7. Sorting

# # Sort a list of numbers in ascending order.
# list_10.sort()
# print(list_10)

# # Sort a list of numbers in descending order.
# list_10.sort(reverse=True)
# print(list_10)

# # 8. Loops

# # Print all elements using:
# lst_1=[12,10,13,44,16,17,33]
# # for loop
# for i in range(len(lst_1)):
#         print(lst_1[i])
# print()
# # while loop
# i=0
# while i<len(lst_1):
#         print(lst_1[i])
#         i+=1
# print()

# # Print only even numbers from a list.
# lst_E=[2,23,66,78,90,45,77]
# for x in lst_E:
#     if x%2==0:
#         print(x)
# print()

# # Print numbers greater than 50.
# i=0
# while i < len(lst_E):
#     if lst_E[i]>50:
#         print(f"{lst_E[i]}")
#     i+=1
# print()
            

# 9. Functions with Lists

# Write a program to find:

# sum of elements
sum_lst=[3,4,5,6]
total=0
for x in sum_lst:
     total+=x
print("sum :",total)

# (or)
sum_lst=[3,4,5,6]
res=sum(sum_lst)
print("sum :",res)

# maximum element
my_list = [10, 20, 30, 40, 50]

maximum = my_list[0]
for x in my_list:
    if x > maximum:
        maximum = x

print("Max =", maximum)
    
# (or)

max_lst=[2,5,3,6,1]
res=max(max_lst)
print("max",res)

# minimum element
my_list = [10, 20, 30, 40, 50]

minimum = my_list[0]
for x in my_list:
    if x < minimum:
        minimum = x

print("Min =", minimum)

# (or)

my_list = [10, 20, 30, 40, 50]
minimum = min(my_list)
print("Minimum =", minimum)

# Write a program to find average of a list.
my_list = [10, 20, 30, 40, 50]

total = 0
for x in my_list:
    total += x

average = total / len(my_list)
print("Average =", average)

# 10. Copying

# Make a copy of a list without using copy().
original = [1, 2, 3, 4]
new_list = list(original)
print(new_list)

# (or)

original = [1, 2, 3, 4]
new_list = [x for x in original]
print(new_list)

# 11. List Operations

# Concatenate two lists.
s_lst=[1,2,3]
l_lst=[4,5,6]
new_lst=s_lst+l_lst
print(new_lst)

# Multiply a list 3 times (repeat elements).
s_lst=[1,2,3]
new_lst=s_lst*3
print(new_lst)

# 🟧 LEVEL 3: ADVANCED PRACTICE QUESTIONS
# 12. List Comprehension

# Create a list of squares from 1 to 20.
squares=[x*x for x in range(1,21)]
print(squares)
# Create a list of even numbers from 1 to 50.
even_no=[x for x in range(1,51) if x%2==0]
print(even_no)
# Convert all strings in a list to uppercase using list comprehension.
words=["apple","banana","carrot","papaya"]
upper_words=[w.upper() for w in words]
print(upper_words)

# 13. Nested Lists

# Create a 2D list (matrix) and print:

# first row

# second column

# Access element 4 from this matrix:

# matrix = [[1, 2], [3, 4]]

# 14. Filtering

# From a list of numbers, create a new list with only:

# positive numbers

# negative numbers

# odd numbers

# 15. String & List Problems

# Convert a string "hello" into a list of characters.

# Join a list ["a","b","c"] into a string "abc".

# 16. Real-world Problems

# Remove all duplicates from a list.

# Count vowels in a list of characters.

# Separate integers and strings from a mixed list.

# Reverse a list without using reverse().

# Check if a list is palindrome.

# Find the second largest number in a list.

# Find the second smallest number.

# Print frequency of each element in a list.

# 17. Logical Problems

# Given a list of numbers, print only the prime numbers.

# Find the sum of digits of each number in a list.

# Create a list of factorials for numbers 1 to 10.

# Remove all even numbers from a list.

# Merge two sorted lists into one sorted list.

# 🟥 LEVEL 4: CHALLENGING QUESTIONS

# Rotate a list by 2 positions (right shift).

# Rotate a list by 3 positions (left shift).

# Find continuous sublist with maximum sum (Kadane’s idea).

# Flatten a nested list (like [1,[2,3],[4,[5]]]).

# Write a program to check if two lists are equal regardless of order.

# Convert a list of tuples into a flat list.

# Remove elements from a list while iterating safely.

# Find common elements between two lists without using set().