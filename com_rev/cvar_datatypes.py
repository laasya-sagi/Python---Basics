# 🟦 1. VARIABLES & DATA TYPES — FULL PRACTICE SET
# 🟩 A. Basics

# Create variables of all data types: int, float, string, bool, list, tuple, dict, set.
a=5
b=7.8
c="string"
d=True
lst=[1,2,3]
tup=(1,2,3)
dic={"a":22,"b":88}
se={1,2,3,4}
e=None
print(a)
print(b)
print(c)
print(d)
print(lst)
print(tup)
print(dic)
print(se)
print(e)
# Check the data type of each variable using type().
a=5
b=7.8
c="string"
d=True
lst=[1,2,3]
tup=(1,2,3)
dic={"a":22,"b":88}
se={1,2,3,4}
e=None
print(type(a),a)
print(type(b),b)
print(type(c),c)
print(type(d),d)
print(type(lst),lst)
print(type(tup),tup)
print(type(dic),dic)
print(type(se),se)
print(type(e),e)

# Swap two variables using a temporary variable.
x=3
y=7
print("before :",x,y)
temp=x
x=y
y=temp
print("after:",x,y)


# Swap two variables without temporary variable.
x=8
y=10
print("before")
print(x,y)
x,y=y,x
print("after")
print(x,y)

# Assign multiple values to multiple variables in one line.
name,age,marks="laasya",21,99
print(marks)

# 🟨 B. Numeric & Boolean

# Add, subtract, multiply, divide two integers.
int_1=45
int_2=5
print("sum=",int_1+int_2)
print("diff=",int_1-int_2)
print("product=",int_1*int_2)
print("div=",int_1/int_2)
print("rem=",int_1%int_2)

# Convert an integer to float and float to integer.
c_1=float(2)
c_2=int(3.14)
print(c_1)
print(c_2)

# Create a boolean variable and print its type.
female=True
print(type(female))

# Evaluate: 5 > 3, 10 == 10, True and False.
print(5>3)
print(10==10)

# 🟧 C. Strings & Casting

# Convert an integer to string and print length.
m=str(1234)
print(len(m))
# Convert string "123" to int and add 10.
n=int("123")
res=n+10
print(res)

# Take two numbers as input (string) and convert them into integers.
inp_1=input("enter the number one: ")
inp_2=input("enter the second number:")
c_inp_1=int(inp_1)
c_inp_2=int(inp_2)
print(c_inp_1,type(c_inp_1))
print(c_inp_2,type(c_inp_2))

# 🟥 D. Real-world Questions

# Store your name, age, and marks in variables and print them.
name="laasya"
age=77
marks=95.0
print(f"My name is {name}, i am {age} years old and i scored {marks} in 1st year.")

# Create a dictionary storing details of 3 students.
dic={
    "shu":99,
    "bhuu":77,
    "duu":44
}
print(dic)

# Convert a list to tuple, and tuple to list.
lst=[2,3,4,5,6]
new_tup=tuple(lst)
print(new_tup,type(new_tup))

# Create a set and show duplicate removal behaviour.
set_1={2,3,4,5,3,2,4,5,3,4,5}
print(set_1)

# Create a complex number and print real & imaginary parts.
z = 4 + 5j
print("Complex number:", z)
print("Real part:", z.real)
print("Imaginary part:", z.imag)