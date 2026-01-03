# 11.	Check if a number is a palindrome using a loop.
n1=345
new_n1=str(n1)
rev_n1=""
for i in range(len(new_n1)-1,-1,-1):
    rev_n1+=new_n1[i]
if new_n1==rev_n1:
    print("palindrome")
else:
    print("not a palindrome")

print(new_n1 , rev_n1)

# ________________________________________
# Section 2: Loop with Strings
# 12.	Count the number of vowels in a given string.
s1="sony".lower()
count=0
for char in s1:
    if char in "aeiou":
        count+=1
print("number of vowels in a given string:",count)
# 13.	Count the number of consonants in a given string.
str="hari".lower()
count=0
for char in str:
    if char.isalpha and char not in "aeiou":
        count+=1
print("number of consonants in a given string:",count)
# 14.	Print each character of a string on a new line.
str="python"
for char in str:
    print(char)
# 15.	Reverse a string using a loop.
str="laasya"
for i in range(len(str)-1,-1,-1):
    print(str[i])
# 16.	Check if a string is a palindrome.
s="maam".lower()
rev_s=s[::-1]
if s==rev_s:
    print("palindrome")
else:
    print("not palindrome")

# 17.	Count the number of words in a sentence.
sen="i love python and ui/ux."
count=0
for word in (sen.split()):
    count+=1
print(count)

# 18.	Find the frequency of each character in a string.
s_f="programming"
d={}
for ch in s_f:
    if ch in d:
        d[ch]+=1
    else:
        d[ch]=1

for key , value in d.items():
    print(key,":",value)


# Section 3: Nested Loops and Patterns

# 19.	Print a square of * of size n.
n=int(input("enter:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*", end=" ")
    print()
# 20.	Print a right-angled triangle of * of height n.
n=int(input("enter:"))
for i in range(1,n+1):
    for j in range(i):
        print("*", end=" ")
    print()

