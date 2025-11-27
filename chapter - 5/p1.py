# 1.
# WAP to find sum of first n mumbers.(using while)
n=int(input("enter:"))
i=1
sum_=0
while i<=n:
    sum_+=i   # add i to sum_
    i += 1      # move to next number
    
print(f"Sum of first {n} numbers is: {sum_}")    

# 2.
# WAP to find the factorial of first n numbers .(using for)
n = int(input("Enter a number: "))
i=1
for num in range(1, n+1):
    fact= 1
    for i in range(1, num+1):
        fact *= i
    print(f"Factorial of {num} is: {fact}")