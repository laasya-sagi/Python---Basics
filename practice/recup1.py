# Section 6: Recursive Functions
#1. Write a recursive function factorial(n) to calculate factorial.
def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)

print(fact(6))
#2. Write a recursive function fibonacci(n) to return the nth Fibonacci number.

#3. Write a recursive function sum_n(n) that returns the sum of first n natural numbers.
def sum_n(n):
    if n==0:
        return 0
    return sum_n(n-1) + n

print(sum_n(3))
#4. Write a recursive function power(base, exp) to calculate base^exp.
# def power(base, exp=2):
    
    

#5. Write a recursive function reverse_string(s) to return the reversed string.
def reverse_string(s,idx=0):
    if idx==len(s):
        return "" 
    return reverse_string(s,idx+1) + s[idx]

print(reverse_string("python"))

# Section 7: Advanced Function Questions

# Write a function that counts vowels in a given string.
str="lAAAsya"
def count(str):
    count=0
    for item in str:
        if item.lower() in "aeiou":
             count+=1
    return count

print(count(str))

# Write a function that counts consonants in a given string.
string="python"
def count(string):
    count=0
    for item in string:
        if item.lower() not in "aeiou":
            count+=1
    return count

print(count(string))

# Write a function that removes duplicates from a list.

# Write a function that returns a list of prime numbers up to n.

# Write a function that checks whether a string is a palindrome.

# Write a function that merges two sorted lists into a single sorted list.

# Write a function that finds the second largest number in a list.
list1=[2,3,4,6,7]
def lar(list):
     res=max(list)

print(lar(list1))

# Write a function that takes a list of numbers and returns a dictionary with keys "even" and "odd" containing the respective numbers.
def e_o(numbers):
    result = {"even": [], "odd": []}   # initialize dictionary with empty lists
    
    for item in numbers:
        if item % 2 == 0:
            result["even"].append(item)   # add to even list
        else:
            result["odd"].append(item)    # add to odd list
            
    return result

numbers = [2,3,4,5,6,7,8,9,10]
print(e_o(numbers))
# Write a function that returns the common elements of two lists.
list1=[1,2,3]
list2=[2,3,4]
def com(list1,list2):
    for item in list1:
        for i in list2:
            if item==i:
                print(item , end=" ")
                  
com(list1,list2)

# using set
list1=[1,2,3]
list2=[2,3,4]
def com(list1,list2):
    common=set(list1) & set(list2)  #intersection
    for item in common:
        print(item ,end =" ")
    
com(list1,list2)
print()
# Write a function calculator(a, b, op) where op can be "+", "-", "*", or "/".
def calculator(a,b,op):
    if op=="+":
        return a+b
    elif op=="-":
        return a-b
    elif op=="*":
        return a*b
    elif op=="/":
        return a/b
    else:
        return "invalid statement"    
res=calculator(a=3,b=2,op="*")
print("result is :",res)