# 1.	Print numbers from 1 to 10 using a for loop.
for i in range(1,11):
    print(i , end=" ")
print()
# 2.	Print numbers from 10 to 1 using a while loop.
i=10
while i:
    print(i , end=" ")
    i-=1
print()
# 3.	Print all even numbers between 1 and 50.
for i in range(1,50+1):
    if(i%2==0):
        print(i , end=" ")
print()
# 4.	Print all odd numbers between 1 and 50.
for i in range(1,51,2):
    print(i , end=" ")
print()
# 5.	Print the sum of the first n natural numbers (input n from user).
n=int(input("enter:"))
sum=0
for i in range(1,n+1):
    sum+=i
print(sum)
# 6.	Print the factorial of a number n.
n=int(input("enter:"))
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)
# 7.	Print the multiplication table of a number n.
n=3
for i in range(1,11):
    print(f"{n}x{i}={n*i}")

# 8.	Print the sum of all even numbers and all odd numbers separately between 1 and 100.
se=0
so=0
for j in range(2,101,2):
        se+=j
print("sum of even no's :",se)
for k in range(1,101,2):
        so+=k
print("sum of odd no's :",so)
# (or)
# se = 0
# so = 0
# for i in range(1, 101):
#     if i % 2 == 0:
#         se += i
#     else:
#         so += i
# print("Sum of even numbers:", se)
# print("Sum of odd numbers:", so)
    
# 9.	Count the number of digits in a given number using a loop.
num=1345
count=0
for ch in str(num):
        count+=1
print("count=",count)

# (or)

number = 78
rev = ""

for ch in str(number)[::-1]:
    rev += ch

print(int(rev))


# 10.	Reverse a number using a loop.
number=78
numb=str(number)
for i in range((len(numb)-1),-1,-1):
     print(numb[i],end="")