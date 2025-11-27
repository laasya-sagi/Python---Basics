# recursive function
#1. print elements from n to 1 
def show(n):
    if n==0:
        return
    print(n)
    show(n-1)

show(3)

# 2.find n!
def fact(n):
    if n==0 or n==1:
        return 1
    return n * fact(n-1)

print(fact(3))

