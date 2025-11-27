# 1.
# print numbers from 1-100
# i=1
# while i<=100:
#     print(i)
#     i+=1
# print("numbers are printed from 1-100")

# 2.
# print numbers from 100-1
# i=100
# while i>=1:
#     print(i)
#     i-=1
# print("numbers are printed from 100-1")

# 3.
# print the multiplication table of number n.
# n=int(input("enter the n:"))
# i=1
# while i<=10:
#     print(f"{n}x{i}=",n*i)
#     i+=1

# 4.
# print the elements of the following list using a loop.
# [1,4,9,16,25,36,49,64,81,100]
# i=1
# while i<=10:
#     res=i*i
#     print(res)
#     # print(f"{i}*{i}=",i*i)
#     i+=1
# (or)
# squares=[]
# x=1
# while x<=10:
#     squares.append(x*x)
#     x+=1
# print(squares)

# another way of seeing this question.
# nums=[1,4,9,16,25,36,49,64,81,100]
# i=0
# while i<len(nums):
#     print(nums[i])
#     i+=1

# 5.
# search for a number x in this tuple using a loop.
# [1,4,9,16,25,36,49,64,81,100]
# n=(1,4,9,16,25,36,49,64,81,100)
# x=int(input("Enter the value:"))
# i=0
# while i<len(n):
#     if n[i]==x:
#         print("Found")         # after finding it still stays in the loop till cond is true.
#     else:
#         print("finding...")
#     i+=1

# it should stop after finding.
n=(1,4,9,16,25,36,49,64,81,100)
x=int(input("Enter the value:"))
found=False
i=0
while i<len(n):
    if n[i]==x:
        print("Found") 
        found=True 
        break       
    i+=1
if not found:
        print("Not Found")