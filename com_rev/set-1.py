# Set-1
# variables , datatypes , conditional statements

# ----------------------------------------------------------------------------------------------

# variables

# A. Beginner

#1. Create a variable name and store your name. Print it.
name= "laasya"
print("name is",name)

#2. What will be the value of x after these lines?
# x = 10
# x = x + 5
# x = x - 3

x=10
x=x+5 #15
x=x-3 #12
print("x" , x)

#3. Swap two variables a and b without using a third variable.
x=5
y=10
print("before swaping:")
print("x = ", x)
print("y = ", y)
x,y=y,x
print("after swaping:")
print("x = ", x)
print("y = ", y)

#4. Predict the output:

# a = 5
# b = a
# a = 10
# print(a, b)  #a=10 , b=5

a = 5
b = a
a = 10
print("a=",a)
print("b=",b)

#5. Create 5 variables in one line (roll, name, age, city, cgpa).
roll, name, age, city, cgpa=690,"laasya",25,"hyd",7.5
print(city)
print(cgpa)
print(age)
print(roll)
print(name)
# B. Intermediate

#6. What happens if two variables point to the same list and one changes it? Show with code.


# Why is this dangerous?

# x = y = z = []


# Predict output:

# a = 3
# b = a
# a += 2
# print(a, b) #a=5 , b=3


# Explain mutability using variables.

# What is variable shadowing? Show an example.

# C. Advanced / Interview

# Explain the difference between binding and copying variables.

# Write a code snippet showing how Python handles variable references internally.

# Write code to show changes in memory id before and after reassignment.

# Why do integers behave differently from lists when modified?

# Explain “namespaces” with an example.


# ----------------------------------------------------------------------------------------------

# Datatypes

# A. Beginner

# Identify the datatypes:

# "Hello"
print(type("hello"))#str

# 23
print(type(23))#int

# 23.0
print(type(23.0))#float

# [1,2,3]
print(type([1,2,3]))#list

# (1,2)
print(type((1,2)))#tuple

# {1,2,3}
print(type({1,2,3}))#set

# {"a":10}
print(type({"a":10}))#dic

# Create examples of:

# list
lst_1=["abc","dfg","hij"]
print(lst_1)
print(type(lst_1))

# tuple
tup_1=("sand","box","apple")
print(tup_1)
print(type(tup_1))

# set
set_1={1,4,5,6}
print(set_1)
print(type(set_1))

# dictionary
dic_1={"s":23,"t":35,"m":77}
print(dic_1)
print(type(dic_1))

# Convert:

# "100" → int

# 101 → float

# 50 → string

# Predict the output:
# print(type(True))    #bool
# print(type(5 > 2))   #bool

print(type(True))    #bool
print(type(5 > 2))   #bool

# B. Intermediate

# Difference between list, tuple, set, dict.

# What is the difference between mutable and immutable? Give examples.

# Predict output:

# a = (1, 2, [3, 4])
# a[2].append(5)
# print(a)


# Why can sets not contain lists?

# Explain hashing and why it matters for datatypes in Python.

# C. Advanced / Interview

# Explain interning of strings.

# What is the difference between:

# ==

# is

# Predict the output and explain:

# a = 256
# b = 256
# print(a is b)

# c = 300
# d = 300
# print(c is d)


# How does Python store small integers?

# Write code to demonstrate that tuples can contain mutable values.

# Explain memory optimization in Python for objects.


# ----------------------------------------------------------------------------------------------

# conditional statements

# A. Beginner

# Write a program to check if a number is positive, negative, or zero.
num=int(input("enter the number:"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("zero")

# Check if a number is even or odd.
num_EorO=int(input("enter the number:"))
if num_EorO % 2==0:
    print("even")
else :
    print("odd")

# Check if two numbers are equal or not.
num_1=int(input("enter the first number:"))
num_2=int(input("enter the second number:"))
if num_1==num_2:
    print("Equal")
elif num_1>num_2:
    print(f"Not equal ,{num_1} is greater than {num_2}")
else:
    print(f"Not equal ,{num_2} is greater than {num_1}")

# Check if a student passes if marks ≥ 35.
marks=int(input("enter the marks of the student:"))
if marks>=35:
    print("pass")
else:
    print("Fail")

# Print “child”, “teenager”, “adult” based on age.
age=int(input("enter the age:"))


# B. Intermediate

# Find the largest of three numbers using if-elif-else.

# Check if a character is a vowel or consonant.

# Grade a student based on marks:

# 90+ → A

# 80–89 → B

# 70–79 → C

# else → Fail

# Check if a year is leap year.

# Check if a number is divisible by both 3 and 5.

# C. Advanced / Interview

# Nested condition example:
# Write code to check if a number is:

# even

# and also divisible by 4

# Use ternary operator to check if a number is odd or even.

# Convert:

# if x > 10:
#      print("Large")
# else:
#      print("Small")


# into a one-liner.

# Explain “truthy” and “falsy” values with examples.

# Predict output:

# a = []
# if a:
#     print("True")
# else:
#     print("False")