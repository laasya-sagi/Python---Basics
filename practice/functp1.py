# Section 1: Basic Function Practice

#1. Write a function greet() that prints "Hello, World!".
def greet():
    print("Hello, World!")

greet()

#2. Write a function add(a, b) that returns the sum of two numbers.
def add(a, b):
    sum=a+b
    return sum

print("sum:" ,add(5,6))

#3. Write a function is_even(n) that returns True if a number is even, otherwise False.
def is_even(n):
    if n%2==0:
        return True
    else:
        return False
    
print(is_even(5))

#4. Write a function square(n) that returns the square of a number.
def square(n):
    sq=n**2
    return sq

print(square(2))

#5. Write a function cube(n) that returns the cube of a number using the square() function inside it.
def cube(n):
    cub=n*square(n)
    return cub

print(cube(3))

# Section 2: Functions with Return Values

#1. Write a function max_of_two(a, b) that returns the larger of two numbers.
def max_of_two(a, b):
    if a>b:
        return f"{a} is the largest."
    else:
        return f"{b} is the largest."
    
print(max_of_two(4, 8))
print(max_of_two(5, 2))

#2. Write a function min_of_three(a, b, c) that returns the smallest of three numbers.
def min_of_three(a,b,c):
    if a<b and a<c:
        return f"{a} is smallest."
    elif b<a and b<c:
        return f"{b} is smallest."
    else:
        return f"{c} is smallest."
    
print(min_of_three(3,5,6))
print(min_of_three(3,1,6))


#3. Write a function factorial(n) that returns the factorial of a number using a loop.
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact

print(factorial(3))


#4. Write a function is_prime(n) that returns True if a number is prime, otherwise False.



#5. Write a function sum_of_list(lst) that returns the sum of all elements in a list.
lst=[2,4,5,6,8,2,3]

def sum_of_list(lst):
    sum=0
    for num in lst:
        sum+=num
    return f"sum : {sum}"

print(sum_of_list(lst))

# Section 3: Functions with Default Arguments

#1. Write a function power(base, exponent=2) that returns the base raised to the exponent.
def power(base,exponent=2):
    return base ** exponent

print(power(3))

#2. Write a function greet_user(name="Guest") that prints "Hello, <name>!".
def greet_user(name="Guest"):
    print(f"Hello, {name}!")

greet_user()
#3. Write a function multiply(a, b=1) that returns the product of a and b.
def multiply(a, b=1):
    prod=a*b
    return prod

print(multiply(2))

#4. Write a function area(length=1, breadth=1) that returns the area of a rectangle.
def area(length=1, breadth=1):
    return length*breadth

print(area())

#5. Write a function calculate_discount(price, discount=10) that returns the price after discount.
def calculate_discount(price, discount=10):
    res=price - (price * discount / 100)
    return res

print(calculate_discount(44))

# Section 4: Functions with Variable Arguments

#1. Write a function sum_all(*args) that returns the sum of any number of arguments.
def sum_all(*args):
    sum=0
    for i in args:
        sum+=i
    return sum

print(sum_all(2,4,5,6,10))

#2. Write a function multiply_all(*numbers) that returns the product of any number of arguments.
def multiply_all(*numbers):
    prod=1
    for i in numbers:
        prod*=i
    return prod

print(multiply_all(2,3,6,7,9,5,7))

#3. Write a function greet_all(*names) that prints "Hello, <name>" for each name.
def greet_all(*names):
    for i in names:
        print(f"Hello, {i}")

greet_all("laasya","hari","sonu","monu","tinku")
#4. Write a function average(*numbers) that returns the average of any number of arguments.
def average(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

print("avg is:", average(1, 2, 3, 4, 5))
#5. Write a function largest(*numbers) that returns the largest number from any number of arguments.
def largest(*numbers):
    big = numbers[0]   # assume first number is largest
    for num in numbers:
        if num > big:
            big = num
    return big

print("largest is:", largest(2, 8, 5, 1, 10, 3))


# Section 5: Functions with Keyword Arguments

#1. Write a function person_info(name, age, city) that prints information in the format "Name: X, Age: Y, City: Z".
def person_info(name, age, city):
    print(f"Name: {name}, Age: {age}, City: {city}")

person_info("laasya", 22, "Hyderabad")
# Write a function describe_pet(pet_name, animal_type="dog") that prints "I have a <animal_type> named <pet_name>".
def describe_pet(pet_name, animal_type="dog"):
    print(f"I have a {animal_type} named {pet_name}")

describe_pet("coco")
# Write a function full_name(first, last, middle="") that prints the full name.
def full_name(first, last, middle=" "):
    print(f"{first}{middle}{last}")
    
full_name("laasya","sagi")

# Write a function order(item, quantity=1, price=0) that prints the total cost.
def order(item, quantity=1, price=0):
    print(f"{item} , cost:{quantity*price}")

order("ballon", 3, 10)

# Write a function greet_people(**kwargs) that prints greetings for all names provided as keyword arguments.
def greet_people(**kwargs):
    for key, value in kwargs.items():
        print(f"Hello, {value}!")

# Example calls
greet_people(person1="Laasya", person2="John", person3="Anu")