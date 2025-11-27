#valid ways to write a string.
str1 = "This is a string."
str2 = 'This is a string.'
str2 = '''This is a string.'''
str3 = "This is my school's class."
print(str3)

#sequence characters

str="Hi , my name is laasya.\nMy age is 20.\nI am using \t tab sequence here."
print(str)

#basic operations

s="hello"
t="world"
print(s+t)

#len of string

p="apna school"
print(len(p))

#Indexing

a="Apna college"
print(a[1])
# a[4]="@"
# print(a) # error , we can only access but not assign and change the values.

#slicing
s="apnacollege"
print(s[1:4])
print(s[:4])
print(s[1:])
n="apple"
print(n[-4:-1])

# string functions
f="i   am a College girl."
print(f.endswith("ge"))
print(f.capitalize())
print(f.replace("a","A"))
print(f.find("am"))
print(f.count("am"))

