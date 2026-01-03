# Section 4: Loops with break, continue, and else
# 31.	Print numbers from 1 to 20 but skip multiples of 3.
i=1
while i<=20:
    if i%3==0:
        i+=1
        continue
    print(i)
    i+=1
print("---------")
# 32.	Print numbers from 1 to 20 but stop if the number is greater than 15.
i=1
while i<=20:
    if i>15:
        break
    print(i)
    i+=1
print("IT BREAKS AT 15")
print("---------")
# 33.	Ask the user to enter numbers until they enter 0.
n=int(input(" enter no"))
while n!=0:
    n=int(input(" enter no"))
else:
    print("THE USER ENTERED O")
print("THE loop ENDS")
print("---------")
# 34.	Keep asking the user to enter a password until it matches a predefined password.
password=input("enter password:")
crt_pass="llll"
while password != crt_pass:
    password=input("enter password:")
else:
    print("THE USER ENTERED THE PASSWORD")
print("THE loop ENDS")
print("---------")

# 35.	Use else in a for loop to check if a number is prime.
# 36.	Print all numbers from 1 to 50 except those divisible by both 2 and 5.
i=0
while i<=50:
    if i%2==0 and i%5==0:
        i+=1
        continue
    print(i)
    i+=1
print("---------")

# ________________________________________

# Section 5: Advanced Loop Logic / Challenges

# 37.	Print all Armstrong numbers between 1 and 1000.
# 38.	Print all perfect numbers between 1 and 1000.
# 39.	Generate Fibonacci series up to n terms.
# 40.	Print all combinations of numbers 1–3 with repetition (like 11,12,13,21…).
for i in range(1,4):
    for j in range(1,4):
        print(f"{i}{j}" , end =" ")
