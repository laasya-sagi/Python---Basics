# functions
# example 
# 1.
def cal_sum(a,b):
    sum=a+b
    print(sum)
    return sum

# more lines of code.

cal_sum(5,10)

# more lines of code.

cal_sum(6,8)

# more lines of code.

cal_sum(2,9)

# example 
# 2.

def cal_diff(a,b):  #function definition , parameters = a,b
    return a-b

difference=cal_diff(5,10)  #function call , arguments = 5,10
print("diff :",difference)


# example
#  3.
# print hello world
def print_hello():
    print("Hello World")

# print("first:")
# print_hello()
# print("second:")
# print_hello()

final=print_hello() # by default here hello world is printed as we are calling the function.
print(final)        # none , as the function doesnt return any value.

# example
# 4.
def say_bye():
    return "bye"

res=say_bye()   # here it doest print anything like before question as there is no print statment in function definition.
print(res)    # bye is printed , because of return

# example 
# 5.
# average of 3 numbers
def no_avg(a,b,c):
    print("avg of three no's : ")
    avg=(a+b+c)//3
    print(avg)
    return avg

result=no_avg(98,97,95)
print(result)

# default parameters
# def cal_prod(a,b):
#     print(a*b)
#     return a*b

# cal_prod()   # error

def cal_prod(a=5,b=1):   # default parameters are assigned.
    print(a*b)
    return a*b

cal_prod()   # 5





