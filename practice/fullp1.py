# 1. Variables & Data Types

# # Write a Python program to swap two variables without using a third variable.
# a=5
# b=6
# a,b=b,a
# print(f"a={a} , b={b}")

# # What will be the output of:

# x = "5"
# y = 5
# print(x * y)

# # output:error (x)
# # output:55555 


# # How can you check the datatype of a variable in Python?
# x="5"
# y=5
# z=6.8
# print(type(x))
# print(type(y))
# print(type(z))

# # Declare variables of type: integer, float, string, boolean, list, tuple, and dictionary.
# x="5"
# y=5
# a=6.8
# p=True
# s=[1,2,3,4,5]
# t=(1,2,3,4,5)
# z={12,34,5,7}
# d={
#     "a":23 , "b":45 ,
# }
# print(type(x))
# print(type(y))
# print(type(a))
# print(type(p))
# print(type(s))
# print(type(t))
# print(type(z))
# print(type(d))

# # What is the difference between mutable and immutable datatypes in Python? Give 2 examples for each.
# # immutable they cannot be changed or altered once created , ex: tuple , string , int , float
# # mutable they can be changed or altered once created , ex: list , set , dict

# # 2. Conditional Statements (if, elif, else)

# # Write a program that takes an integer input and prints whether it is positive, negative, or zero.
# n=int(input("enter:"))
# if n>=1:
#     print("POSITIVE")
# elif n<0:
#     print("NEGATIVE")
# else:
#     print("ZERO")

# # Write a program that takes marks as input and prints grades:

# # Marks ≥ 90 → "A"

# # Marks ≥ 75 → "B"

# # Marks ≥ 50 → "C"

# # Else → "Fail"
# marks=int(input("enter:"))
# if marks >= 90:
#     print("A")
# elif marks>=75:
#     print("B")
# elif marks>=50:
#     print("C")
# else:
#     print("Fail")

# # Check if a given year is a leap year or not.
# year=int(input("enter:"))
# if (year%4==0 and year%100!=0) or (year%400==0):
#     print("leap year")
# else:
#     print("not a leap year")

# # Write a program to check if a character entered by the user is a vowel or consonant.
# char = input("enter: ")
# if char.isalpha():   # check if it's an alphabet
#     if char.lower() in "aeiou":
#         print("vowel")
#     else:
#         print("consonant")
# else:
#     print("not an alphabet")

# # Predict the output:

# # x = 10
# # if x > 5:
# #     if x < 15:
# #         print("Between 5 and 15")
# #     else:
# #         print("Greater than 15")
# # else:
# #     print("Smaller than 5")

# # output:Between 5 and 15

# # 3. Lists

# # Create a list of numbers and find the sum of all elements.
# l1=[1,2,3,4,5]
# sum=0
# for item in l1:
#     sum+=item
# print("sum of all list nos:",sum)

# # Write a program to find the largest and smallest number in a list without using built-in functions.
# l2=[3,4,5,6,8,9]
# largest=l2[0]
# for i in l2:
#     if i>largest:
#         largest=i
# print(largest)
# smallest=l2[0]               # how can i store smallest is my question
# for i in l2:
#     if i<smallest:
#         smallest=i
# print(smallest)


# # Reverse a list without using the reverse() function.
# l3=[3,4,2,6,7]
# for i in range(len(l3)-1,-1,-1):
#     print(l3[i])

# # Write a program that counts how many times a given element appears in a list.
# l4=[2,2,4,4,5,5,6]
# ele=int(input("enter element:"))
# count=0
# for item in l4:
#     if item==ele:
#         count+=1
# print(count)

# # Write a program that counts how many times each element appears in a list.
# l5=[2,3,4,3,3,5,2,6]
# freq={}
# for item in l5:
#     if item in freq:
#         freq[item]+=1
#     else:
#         freq[item]= 1

# for key, value in freq.items():
#     print(f"{key} appears {value} times")


# # Convert a list into a set and explain the difference between them.
# l3=[2,3,4,5,6]
# res=set(l3)
# print(type(res))

# 4. Tuples

# Create a tuple with at least 5 elements and access the 2nd and 4th element.
t1=(2,3,4,5,6)
print(len(t1))
print(t1[2])
print(t1[4])

# Write a program to convert a tuple into a list and a list into a tuple.
t2=(2,3,4,5,66,6)
con_t2=list(t2)
print("it should be list.",type(con_t2))
con_l2=tuple(con_t2)
print("it should be tuple.",type(con_l2))
# Can you modify an element inside a tuple? If not, how can you still "change" it?


# Write a program to find the index of an element in a tuple.
t3=[1,2,3,4,5]
ele=2
for ele in t3:
    print()

# Create a nested tuple and access the inner elements.
nt=(1,2,(3,4,5),6)
print("inner elements of tuple are: ",nt[2])

# 5. Dictionaries

# Create a dictionary with keys as student names and values as their marks. Print all students who scored above 80.
# dict1={
#         "laasya":40,
#         "cap":35,
#         "dear":45,
#         "yest":87,
# }
# for item in dict1:
#     if item[] > 80 :
#         print(item)


# Write a program to merge two dictionaries.

# Remove a key from a dictionary safely (without error if key doesn’t exist).

# Write a program to count the frequency of characters in a string using a dictionary.

# Explain the difference between dict.get() and direct key access dict[key].

# 6. Loops

# Print the multiplication table of a number using a for loop.
# n=int(input("enter:"))
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")

# Write a program that prints all even numbers from 1 to 100.
for i in range(1,101):
    if i%2==0:
        print(i,end=" ")

# Use a while loop to calculate the factorial of a number.
n=int(input("enter n:"))
for i in range(1,n+1):
    print(n*i)

# Print a pattern using nested loops:

# *
# **
# ***
# ****
n=int(input("enter:"))
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()


# What is the difference between break and continue? Give an example for each.

# 7. Functions

# Write a function that takes two numbers and returns their sum.
def sum_no(a,b):
    sum=a+b
    return sum

print("sum of two nos:",sum_no(2,3))

# Write a function that checks if a number is prime.

# Write a function that accepts a string and returns it in reverse.
string="laasya"
def reve_st(string,idx=0):
    for i in range(len(string)-1,-1,-1):
        print(idx[i])

reve_st(string)

# Write a function that takes a list of numbers and returns the maximum value.

# What is the difference between parameters and arguments in functions?

# 8. Recursion

# Write a recursive function to calculate factorial of a number.

# Write a recursive function to find the nth Fibonacci number.

# Write a recursive function to calculate the sum of digits of a number.

# Write a recursive function to print numbers from 1 to N.

# Explain why recursion may cause a stack overflow (RecursionError) in Python.

# 9. Mixed Concept (Logical Practice)

# Write a Python program to count vowels and consonants in a string.

# Write a program to check if a string is a palindrome (use slicing and also recursion).

# Write a program to flatten a nested list. Example:

# Input: [[1,2],[3,4],[5,[6,7]]]
# Output: [1,2,3,4,5,6,7]


# Write a program that uses a dictionary to store student marks and print the topper’s name.

# Write a recursive function to calculate the greatest common divisor (GCD) of two numbers.