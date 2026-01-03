# # 1.
# # Create and Print Variables
# # Create three variables: name (string), age (integer), height (float).
# # Print: “My name is ___, I am ___ years old, and my height is ___ meters.”
# name=input("Enter the name:")
# age=int(input("Enter the no:"))
# height=float(input("Enter the height:"))
# print(f"My name is {name},I am {age} years old,and my height is {height} meters.")

# # 2.
# # Swap Values
# # Swap two variables a and b without using a third variable.
# # Test with numbers and strings.
# a=23
# b=12
# print("before:",a,b)
# print("after:",b,a)

# # 3.
# # Rectangle Area
# # Ask the user for length and breadth and print the area of the rectangle.
# length=float(input("Enter length:"))
# breadth=float(input("Enter breadth:"))
# print("Area of rectangle is:",length*breadth)

# # 4.
# # Circle Area
# # Ask the user for the radius of a circle and calculate the area. Use 3.14 for π.
# radius=float(input("Enter radius:"))
# area=3.14*radius**2
# print("Area of circle is:",area)

# # 5.
# # Temperature Conversion
# # Take temperature in Celsius from the user and convert it to Fahrenheit.
# celsius=float(input("Enter the value:"))
# fahrenheit = (celsius * 9/5) + 32
# print(f"{celsius}°C is equal to {fahrenheit}°F")

# # 6.
# # String Manipulation
# # Take a string from the user and print:
# # Uppercase
# # Lowercase
# # Length of the string
# # First and last character
# str=input("Enter the string:")
# print("Uppercase:",str.upper())
# print("Lowercase:",str.lower())
# print("Length of string:",len(str))
# print("First ch:",str[0])
# print("last ch:",str[-1])

# # 7.
# # Palindrome Check
# # Ask the user for a word and check if it’s a palindrome.
# word=input("Enter the Word:")
# word_copy=word[::-1]
# if(word==word_copy):
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# # 8.
# # Vowel Counter
# # Count the number of vowels (a, e, i, o, u) in a user-provided string.
# str=input("Enter the string:")
# a=str.count('a')
# e=str.count('e')
# i=str.count('i')
# o=str.count('o')
# u=str.count('u')
# final=a+e+i+o+u
# print("Toatal=",final)

# # 9.
# # Character Occurrence
# # Ask the user for a string and a character. Count how many times that character appears in the string.
# str=input("Enter the string:")
# cha=input("Enter the cha:")
# res=str.count(cha)
# print("The no of times the character appears is:",res)

# # 10.
# # Reverse String
# # Reverse the string entered by the user and print it.
# sen=input("Enter the string:")
# print(sen[::-1]) #[start:stop:step]

