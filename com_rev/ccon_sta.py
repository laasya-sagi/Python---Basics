# 🟦 2. CONDITIONAL STATEMENTS — FULL PRACTICE SET
# 🟩 A. Basic if

# Check if a number is positive.
num=int(input("enter the number:"))
if num>0:
    print("positive")
elif num<0:
    print("Negative")
else:
    print("zero")

# Check if a person is adult (≥ 18).
age=int(input("enter the number:"))
if age >=18:
    print("adult")
else:
    print("child")

# Check if a number is even or odd.
no=int(input("enter the number:"))
if no%2==0:
    print("even")
else:
    print("odd")

# 🟨 B. if–else

# Check if a number is divisible by 5.
no_5=int(input("enter the number:"))
if no_5%5==0:
    print("yes")
else:
    print("no")

# Check if a number entered by the user is greater than 100 or not.
num_100=int(input("enter the number:"))
if num_100>100:
    print("greater")
else:
    print("smaller")

# Print the largest of two numbers.
fir=int(input("enter the number:"))
sec=int(input("enter the number:"))
if fir>sec:
    print(f"{fir} is gratest among {fir} , {sec}")
elif sec>fir:
    print(f"{sec} is gratest among {fir} , {sec}")
else:
    print(f"Both are equal.")

# 🟧 C. if–elif–else

# Grade a student based on marks:

# ≥90: A

# ≥75: B

# ≥60: C

# else: Fail
marks=int(input("enter the number:"))
if marks>=90:
    print("A")
elif marks>=75:
    print("B")
elif marks>=60:
    print("C") 
else:
    print("Fail")

# Write a program to find the largest of three numbers.
f1=int(input("enter the number 1:"))
f2=int(input("enter the number 2:"))
f3=int(input("enter the number 3:"))
if f1>=f2 and f1>=f3:
    print(f"{f1} is greatest.")
elif f2>=f3:
    print(f"{f2} is greatest.")
else:
    print(f"{f3} is greatest.")

# Check if a person is child, teen, adult, or senior.
person=int(input("enter the age:"))
if person <= 10:
    print("child")
elif person <= 19:
    print("Teen")
elif person <=59:
    print("Adult")
else:
    print("Senior")

# 🟥 D. Nested if

# Ask the user for gender and age; print eligibility based on both.
gender=input("enter the gender:").lower()
age=int(input("enter the age:"))
if age>18 :
    if gender == "female":
        print("elligible")
    else:
        print("not elligible")
else:
    print("below the age limit.")

# Check if a number is both even and greater than 50.
num_e = int(input("Enter number: "))

if num_e % 2 == 0:
    if num_e > 50:
        print("Even and greater than 50")
    else:
        print("Even but not greater than 50")
else:
    if num_e > 50:
        print("Greater than 50 but not even")
    else:
        print("Neither even nor greater than 50")
# Print if a character is vowel or consonant.
cha=input("enter the character:").lower()
if cha in "aeiou":
    print("vowels")
else:
    print("consonants")
# 🟪 E. Logical Operators

# Print if a number is between 10 and 20.
number=int(input("enter the number:"))
if 10 < num < 20:
    print(number)
else:
    print("Does not exist")

# Print if a year is a leap year:
# divisible by 4
# but not divisible by 100
# unless divisible by 400
year=input("enter the year:")
if(year%4==0 and year%100!=0) or (year%400==0):
    print("leap year")
else:
    print("not leap year")

# Check if a character is alphabet, digit, or special symbol.
ch = input("Enter a character: ")

if ch.isalpha():
    print("Alphabet")
elif ch.isdigit():
    print("Digit")
else:
    print("Special Symbol")

# 🟫 F. Real-world Challenges

# Accept marks of 5 subjects and print pass/fail (pass ≥ 35).
for i in range(1,6):
    marks=int(input("enter the marks:"))
    if marks<35:
        passed=False
if passed:
    print("pass")
else:
    print("fail")

# Electricity bill calculation based on consumption slabs.
units = int(input("Enter units used: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10

print("Total Bill =", bill)
# 3. Simple calculator

# Simple calculator using if-elif-else (+, -, *, /).
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+,-,*,/): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
else:
    print("Invalid operator")

# Check if the input is uppercase, lowercase, digit, or symbol.
ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Symbol")

# ATM cash withdrawal logic with balance checking.
balance = 5000
amount = int(input("Enter withdrawal amount: "))

if amount <= 0:
    print("Invalid amount")
elif amount > balance:
    print("Insufficient balance")
elif amount % 100 != 0:
    print("Enter amount in multiples of 100")
else:
    balance -= amount
    print("Withdrawal successful! Remaining balance =", balance)