# 1.
# Positive, Negative, or Zero
# Check if a number is positive, negative, or zero.
# num=int(input("Enter the num:"))
# if(num>0):
#     print(f"{num} is positive.")
# elif(num<0):
#     print(f"{num} is negative.")
# else:
#     print("Number is zero.")

# 2.
# Even or Odd
# Check if a number is even or odd.
# num=int(input("Enter the num:"))
# if(num%2==0):
#     print(f"{num} is EVEN.")
# else:
#     print(f"{num} is ODD.")

# 3.
# Age Group
# Ask for age and print:
# Child (<13)
# Teenager (13–19)
# Adult (20–59)
# Senior (60+)
# num=int(input("Enter the num:"))
# if(num<13):
#     print("Child")
# elif(13<=num<=19):
#     print("Teenager")
# elif(20<=num<=59):
#     print("Adult")
# else:
#     print("Senior")

# 4.
# Largest of Three Numbers
# Ask for three numbers and print the largest one.
# n1=int(input("Enter the num:"))
# n2=int(input("Enter the num:"))
# n3=int(input("Enter the num:"))
# if(n1>=n2 and n1>=n3):
#     print(f"{n1} is the largest one in {n1},{n2},{n3}")
# elif(n2>=n1 and n2>=n3):
#     print(f"{n2} is the largest one in {n1},{n2},{n3}")
# else:
#     print(f"{n3} is the largest one in {n1},{n2},{n3}")

# 5.
# Divisibility Check
# Check if a number is divisible by 3, 5, or both.
# num=int(input("Enter the num:"))
# if(num%3==0 and num%5==0):
#     print(f"The {num} is divisible by both 3 and 5.")
# elif(num%3==0):
#     print(f"{num} is divisible by 3.")
# elif(num%5==0):
#     print(f"{num} is divisible by 5.")
# else:
#     print(f"{num} is not divisible by 3 or 5.")


# 17.
# Grade Calculator
# Ask the user for marks (0–100) and print grades:
# 90+ → A
# # 80–89 → B
# # 70–79 → C
# # 60–69 → D
# # <60 → F
# num=int(input("Enter the no:"))
# if(0<=num<=100):
#     if(num>=90):
#         print("A")
#     elif(80<=num<=89):
#         print("B")
#     elif(70<=num<=79):
#         print("C")
#     elif(60<=num<=69):
#         print("D")
#     else:
#         print("F")
# else:
#     print("Invalid")


# 18.
# Simple Calculator
# Ask the user for two numbers and an operation (+, -, *, /). Print the result.
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
op = input("Enter operation (+, -, *, /): ")

if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 != 0:   # avoid divide by zero error
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero")
else:
    print("Invalid operation")





# 20.
# FizzBuzz Beginner
# Print numbers from 1–20. For multiples of 3 print “Fizz”, 
# for multiples of 5 print “Buzz”, for multiples of both print “FizzBuzz”.
# num=int(input("Enter the no:"))
# if(num<=20):
#     if(num%3==0 and num%5==0):
#         print("FizzBuzz")
#     elif(num%3==0):
#         print("Fizz")
#     elif(num%5==0):
#         print("Buzz")
#     else:
#         print("Number is not divisible by both 3 or 5.")
# else:
#     print("Number not in range.")

