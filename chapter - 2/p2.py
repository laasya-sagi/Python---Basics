#1. WAP to check if a number entered  by the user is odd or even.
num=int(input("Enter the no:"))
if(num%2==0):
    number="Even"
else:
    number="Odd"
print("Entered number is:",number)

# 2. WAP to find the greatest of 3 numbers entered by the user.
f1=int(input("Enter the no:"))
f2=int(input("Enter the no:"))
f3=int(input("Enter the no:"))
if(f1>=f2 and f1>=f3):
    print("The first no ",f1 ,"is gratest.")
# elif(f2>f1 and f2>f3):  
elif(f2>=f3):#,as id first cond is false f2 is only greater.
    print("The second no ",f2 ,"is gratest.")
else:
    print("The third no ",f3 ,"is gratest.")

# 2. WAP to find the greatest of 4 numbers entered by the user.
f1=int(input("Enter the first no:"))
f2=int(input("Enter the second no:"))
f3=int(input("Enter the third no:"))
f4=int(input("Enter the fourth no:"))
if(f1>=f2 and f1>=f3):
    if(f1>=f4):
        print("f1 is greatest=",f1)
    else:
        print("f4 is greatest=",f4)
elif(f2>=f3 and f2>=f4):
    print("f2 is greatest=",f2)
elif(f3>=f4):
    print("f3 is the greatest=",f3)
else:
    print("f4 is the greatest=",f4)

# WAP to check a number is a multiple of 7 or not ?
num=int(input("Enter the no:"))
if(num%7==0):
    print(f"{num} is mul of 7.")
else:
    print(" %d is not a mul of 7."% num)
    










