# Section 1: for loops
# 1.
# Print numbers from 1 to 10:
for i in range(1,10+1):
    print(i)

# 2.
# Print even numbers between 2 and 20:
for i in range(2, 21, 2):
    print(i)

# 3.
# Print the multiplication table of a number n (user input):
n = int(input("Enter number: "))
for i in range(1,11):
    print(n, "*", i, "=",n*i)

# 4.
# Print squares of numbers from 1 to 10:
for i in range(1,10+1):
    print(i**2)

# 5.
# Print letters of the string "Python" one by one:
for ch in "Python":
    print(ch)

# Section 2: while loops

# 6.
# Print numbers from 10 down to 1:

i = 10
while i >=1:
    print(i)
    i -= 1

# 7.
# Keep asking user input until they enter 0:

num = int(input("Enter number: "))
while num!=0:
    num = int(input("Enter number: "))
print("You entered 0, exiting the loop!")


# 8.
# Calculate sum of numbers entered until a negative number is entered:

total = 0
num = int(input("Enter number: "))
while num>1:
    total += num
    num = int(input("Enter number: "))
print(total)
# (0r)
total = 0
while True:
    num = int(input("Enter number: "))
    
    if num < 0:  # check if negative
        print("Negative number entered, stopping the loop!")
        break   # exit the loop
    
    total += num  # add to total if number is non-negative

print("Total sum of numbers entered:", total)



# Section 3: break and continue

# 9.
# Print numbers 1 to 20, skip multiples of 3:

for i in range(1, 21):
    if i % 3 == 0:
        i+=1
        continue
    print(i)

# 10.
# Print numbers 1 to 20, stop if number > 15:

for i in range(1, 21):
    if i>15:
        break
    print(i)

# 11.
# Ask user for 5 numbers, print only positives:

for i in range(5):
    num = int(input("Enter number: "))
    if num%2!=0:
        i+=1
        continue
    print(num)
