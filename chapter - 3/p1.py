# # 1.WAP to ask the user for 3 favourite movies and store them in a list.
# first=input("enter the movie name:")
# second=input("enter the movie name:")
# third=input("enter the movie name:")
# list=[]
# list.append(first)
# list.append(second)
# list.append(third)
# print(list)
# print(len(list))
# print(type(list))


# 2.WAP to check if a list contains a palindrome of elements.
# l1=[1,2,1]
# copy_l1=l1.copy()
# new=copy_l1.reverse()

# if(l1==new):
#     print("palindrome")
# else:
#     print("Not")

# WAP to count the number of students with the 'A' grade in the following tuple.
tup=('C','D','A','A','B','B','A')
print("Number of students with 'A' grade :",tup.count('A')) 

# Store the above values in a list and sort them from A to D 
list=['C','D','A','A','B','B','A']
list.sort()
print(list)
