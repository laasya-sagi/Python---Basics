# Basic for loop

# 1. Print numbers from 1 to 10.
# using for
for i in range(1,10+1):
    print(i)
# using while
i=1
while i <=10:
    print(i)
    i+=1

# 2. Print all even numbers between 1 and 20.
# using for
for i in range(2,20+1,2):
    print(i)
# using while
i=1
while i <=20:
    if i%2==0:
        print(i)
    i+=1
# 3.  Print the multiplication table of a number entered by the user.
# using for
n=int(input("enter n:"))
for i in range (1,11):
    print(f"{n}*{i}={n*i}")
# using while
n=int(input("enter n:"))
i=1
while i <=10:
    print(f"{n}*{i}={n*i}")
    i+=1

# 2. Basic while loop

# 1.Print numbers from 10 down to 1.
# using for
for i in range(10,0,-1):
    print(i)
# using for
i=10
while i >=1:
    print(i)
    i-=1

# 2.Keep asking the user to enter a number until they enter 0.
num=int(input("enter:"))
while num!=0:
    num=int(input("enter:"))
print("o enterd , code stops")


# 3.Calculate the sum of numbers entered by the user until they enter a negative number.
total=0
num=int(input("enter:"))
while num>=0:
    total+=num
    num=int(input("enter:"))
print("Negative no entered , code stops")

# 3. Loop with break and continue

# 1. Print numbers from 1 to 20, but skip multiples of 3.
# using for
# for i in range(1,20+1):      
#     if i%3==0:
#         continue
#     print(i)

#using while
# i=1
# while i<=20:
#     if i%3==0:
#         i+=1
#         continue
#     print(i)
#     i+=1

# 2. Print numbers from 1 to 20, but stop if you reach a number greater than 15.
# using for
# for i in range(1,20+1):
#     if i > 15:
#         break
#     print(i)
# print("numbers will not be printed after this.")

# using while
# i=1
# while i <=20:
#     if i > 15:
#         break
#     print(i)
#     i+=1
# print("numbers will not be printed after this.")


# 3. Ask the user for 5 numbers and print only the positive ones.
# using for
# for i in range(5+1):
#     num=int(input("enter the num:"))
#     if num < 0:
#         continue
#     print(num)
    
# using while
# i = 0
# while i < 5:
#     num = int(input("Enter the number: "))
#     if num <= 0:
#         i += 1
#         continue
#     print(num)
#     i += 1
