# SET 2 — STRINGS (Slicing, Methods, Operations)

# 40 Questions

# 1.
# Slice "python" to get "tho".
str1="Python"
print(str1[2:5])
# Reverse string without using built-ins.
print(str1[::-1])

# 2.
# Check if a string is palindrome (no loops allowed).
str2="python"
w=str2[0:len(str2)]
r_w=str2[::-1]
if(w==r_w):
    print("palindrome")
else:
    print("no")

# 3.
# Count vowels in "hello world".
str="hello world"
vowels="aeiou"
count=0
for ch in str:
    if ch in vowels:
        count+=1
    
print(count)


# 10 Python String-Loop Practice Questions
# 1️⃣ Count how many consonants are in a string.
# Input: "hello world"
# (Consonants = all letters except a, e, i, o, u)

# 2️⃣ Count uppercase letters in "HeLLo WoRLD"
# 3️⃣ Count digits in the string

# Input: "abc123xyz45"

# 4️⃣ Count spaces in "Python is fun"
# 5️⃣ Reverse a string using a loop (not slicing).
# 6️⃣ Count how many times each vowel appears.

# Input: "programming is awesome"

# Output example format (not actual answer):

# a: ?
# e: ?
# i: ?
# o: ?
# u: ?

# 7️⃣ Check if string is palindrome (same forwards and backwards).

# Input examples: "madam", "python"

# 8️⃣ Count how many special characters exist

# Special = not a letter, not a digit
# Input: "Hello@2025!"

# 9️⃣ Remove all vowels from a string

# Input: "beautiful"

# Output: "btfl"

# 🔟 Count repeated characters (characters that appear more than once).

# Input: "mississippi"

# Output example (not actual):

# s: ?
# i: ?
# ...


# Remove spaces from "a b c".

# Output:

# print("HELLO".lower())


# Replace "abc" → "xyz" in a long string.

# What does "hello".title() do?

# Check if string contains only digits.

# Extract file extension from "notes.txt".

# Output:

# print("abc".find("z"))


# Difference between .find() and .index()?

# Convert snake_case to camelCase.

# String formatting with format() — print "I am 21".

# f-string with 2 decimal places.

# Center text in 20 width.

# Find all occurrences of "is" in "this is awesome".

# Remove all punctuation from a string.

# What does " hi ".strip() do?

# Check if "Hello" starts with "He".

# Join list ["a","b","c"] → "a-b-c".

# Output:

# print("hello".replace("l","L",1))


# Format integer into binary string.

# Reverse words: "hello world" → "world hello".

# Count frequency of characters.

# Detect anagram.

# Output:

# print("ab" in "abc")


# Convert "PYThOn" → "python".

# Extract substring between two markers.

# Remove duplicates from a string.

# Check if string is alpha-numeric.

# Pad string with zeros to length 5.

# Using regex: extract all numbers from "a12b3".

# What does "".join(sorted("dcba")) give?

# Get ASCII code of 'A'.

# Convert ASCII code 97 → char.

# Output:

# print("a" < "b")


# Explain immutability of strings.

# Why does "a" * 0 return empty string?

# Output:

# print("abc".upper().isupper())