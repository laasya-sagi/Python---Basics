# 1.
# WAP to print the length of the list (use list as parameter.)
subjects=["python","java","c","c++","javascript"]
names=["laasya","hari","sony","swathi","sushma","dharmik","sonu"]

def print_len(list):
    print(len(list))

print_len(names)
print_len(subjects)

# 2.
# WAP to print the elements of a list in a single line.(list is parameter)
subjects=["python","java","c","c++","javascript"]
names=["laasya","hari","sony","swathi","sushma","dharmik","sonu"]

def print_ele(list):
    for item in list:
        print(item , end=" ")
    print()

print_ele(names)
print_ele(subjects)

# 3.
# WAP to find factorial of n. (n is parameter)

def val_fact(n):
    res=1
    for i in range(1,n+1):
        res*=i
    print(res)

val_fact(4)

# 4.
# WAP to convert USD to INR
def converter(usd_val):
    inr_val=usd_val*83
    return f"{usd_val} usd = {inr_val} inr"

res=converter(2)
print(res)
    
# 5.
# WAP to take input from user and say it is odd or even.
def O_E():
    n=int(input("enter no:"))
    if n%2==0:
        print("EVEN")
    else:
        print("ODD")
    
O_E()

# (or)

def O_E(n):
    if n%2==0:
        print("EVEN")
    else:
        print("ODD")
    
n=int(input("enter no:"))
O_E(n)

