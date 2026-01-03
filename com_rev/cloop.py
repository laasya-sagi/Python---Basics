# Loops

# Print numbers from 1 to 20.
# print("1-20")
# for i in range(1,21):
#     print(i)
# # (or)
# print()
# i=1
# while i <= 20:
#     print(i)
#     i+=1
# Print even numbers from 1 to 50.
# print("1-50 (even)")
# for i in range(2,51,2):
#     print(i)
# # (or)
i=1
while i <=50:
    if i%2==0:
        print(i)
    i+=1
# Find the sum of numbers from 1 to N.
n=int(input("enter n:"))
total=0
for i in range(1,n+1):
    total+=i
print(total)

# Count the number of digits in a number.


# Print the multiplication table of any number.


# Reverse a number using a loop.

# Find the factorial of a number.

# Count how many times a character appears in a string.

# Print all prime numbers between 1 and 100.

# Check if a number is an Armstrong number.

# Print the Fibonacci series up to N terms.

# Print the pattern:

# *
# **
# ***
# ****

for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()