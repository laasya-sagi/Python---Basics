# FOR - LOOPS
# 1.
# print numbers 1-5 using loops 
for i in range(1,6):
    print(i , end=" ")
print()

# 2.
# print squares of numbers from 1-5
for i in range(1,6):
    print(i*i,end=" ")
print()

# 3.
# print all even numbers from 1-10
for i in range(2,11,2):
    print(i,end=" ")
print()

# {or}
for i in range(2,11):
    if i%2==0:
        print(i , end=" ")
print()

# 4.
# calculate sum of numbers from 1-10
count=0
for i in range(1,11):
    count+=i

print("count=",count)


# 5.
# print the word "python" in reverse using for-loop
str="python"
for i in range(len(str)-1,-1,-1):
    print(str[i],end="")
print()

# 6.
# count the number of vowels in the word education.
word="education".lower()
count=0
for i in range(len(word)-1,-1,-1):
    if word[i] in "aeiou":
        count+=1
print("count=",count)
           
# 7.
# print fabinocii series of first 10 numbers.
n=10
a,b=0,1
for i in range(n):
    print(a , end=" ")
    a,b=b,a+b

# 8.
# calculate the factorial of a given number.
num=int(input("enter the number:"))
y=1
for i in range(1,num+1):
    y*=i

print("fact",y)

# 9.
# check given number is prime or not ?
n=int(input("enter the n:"))

# assume
if n<=1:
    print("not a prime number.")
else:
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            print("not a prime number")
            break
    else:
        print("prime number")


